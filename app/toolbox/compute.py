# from Bio import pairwise2 # deprecated
from Bio.Align import PairwiseAligner

from Bio.Seq import Seq

# from Bio.Alphabet import IUPAC
from Bio.SeqRecord import SeqRecord
from Bio.SeqUtils import gc_fraction, MeltingTemp
from typing import Dict, Generator, List, Tuple


def convert_unit(value: float, unit: str) -> str:
    """
        The Vehicle object contains a lot of vehicles

    Args:
        arg (str): The arg is used for...
        *args: The variable arguments are used for...
        **kwargs: The keyword arguments are used for...

    Attributes:
        arg (str): This is where we store arg,
    """
    if value > 0.001:
        return f"{value:.3f} {unit}"
    elif value <= 0.001 and value > 0.000001:
        return f"{value * 1000:.3f} m{unit}"
    elif value <= 0.000001 and value > 0.000000001:
        return f"{value * 1000000:.3f} u{unit}"
    else:
        return f"{value * 1000000000:.3f} n{unit}"


def broth_maker(broth_type: int, volume: float) -> Dict[str, float]:
    """
    several broth type and just multiply volume
    """
    dict_LB = {"NaCl": 10, "Tryptone": 10, "Yeast extract": 5}
    dict_LB_agar = {"NaCl": 10, "Tryptone": 10, "Yeast extract": 5, "Agar": 15}
    dict_SB = {"Tryptone": 30, "Yeast extract": 20, "MOPS": 10, "5N NaOH": 4}
    dict_SOB = {"NaCl": 5, "Tryptone": 20, "Yeast extract": 5, "MgSO4": 0.5}
    dict_2xYT = {"NaCl": 5, "Tryptone": 16, "Yeast extract": 10}
    dict_2xYT_GA = {"NaCl": 5, "Tryptone": 16, "Yeast extract": 10, "Glucose": 18}
    my_dict = {"ingredient1": 100, "ingredient2": 10, "ingredient3": 1}

    if broth_type == 1:
        my_dict = dict_LB
    elif broth_type == 2:
        my_dict = dict_LB_agar
    elif broth_type == 3:
        my_dict = dict_SB
    elif broth_type == 4:
        my_dict = dict_SOB
    elif broth_type == 5:
        my_dict = dict_2xYT
    elif broth_type == 6:
        my_dict = dict_2xYT_GA

    # code the selection methods
    for key in my_dict:
        my_dict[key] = my_dict[key] * volume
    return my_dict


def read_fasta(fp: str) -> Generator[Tuple[str, str], None, None]:
    name, seq = None, []
    for line in fp.split():
        # line = line.rstrip()
        if line.startswith(">"):
            if name:
                yield (name, "".join(seq))
            name, seq = line[1:], []
        else:
            seq.append(line)
    if name:
        yield (name, "".join(seq))


def multi_record(x: Generator[Tuple[str, str], None, None]) -> List[SeqRecord]:
    result = []
    for name, seq in x:
        result.append(SeqRecord(Seq(seq), id=name))
    return result


def dna_alignment(target_seq: str, query_seq: str) -> Dict[str, str]:
    """
    Read template Fasta file: should be ATG to TAG
    """
    name, seq = None, []
    for line in target_seq.split():
        if line.startswith(">"):
            name, seq = line[1:], []
        else:
            seq.append(line)

    target_DNA = SeqRecord(Seq("".join(seq)), id=name)
    target_Protein = target_DNA.translate()

    align_result = {}
    for seq_record in multi_record(read_fasta(query_seq)):
        alignments = PairwiseAligner.align.localms(
            seq_record.seq,
            target_DNA.seq,
            2,
            -3,
            -2,
            -2,
        )
        align_result[seq_record.id + ": DNA alignment"] = (
            PairwiseAligner.format_alignment(
                *alignments[0],
            )
        )
        rev_sequence = seq_record.reverse_complement()
        rev_alignments = PairwiseAligner.align.localms(
            rev_sequence.seq,
            target_DNA.seq,
            2,
            -3,
            -2,
            -2,
        )
        align_result[seq_record.id + ": DNA alignment_rev"] = (
            PairwiseAligner.format_alignment(*rev_alignments[0])
        )
        # protein alginments
        forward_1 = seq_record.seq[0::].translate()
        forward_2 = seq_record.seq[1::].translate()
        forward_3 = seq_record.seq[2::].translate()
        reverse_1 = seq_record.seq[:0:-1].translate()  # reverse frame
        reverse_2 = seq_record.seq[:1:-1].translate()
        reverse_3 = seq_record.seq[:2:-1].translate()
        # frame of protein
        frame = [forward_1, forward_2, forward_3, reverse_1, reverse_2, reverse_3]
        # for loop
        try:
            for num, seq in enumerate(frame):
                alignments = PairwiseAligner.align.localms(
                    seq,
                    target_Protein.seq,
                    2,
                    -3,
                    -2,
                    -2,
                )
                align_result[seq_record.id + ": Protein align_" + str(num + 1)] = (
                    PairwiseAligner.format_alignment(*alignments[0])
                )
            return align_result
        except:
            return align_result


def dna_oligo_analysis(target_dna: str) -> Dict[str, str]:
    """
    return should be dict type, GC_contents, Tm_value, Reverse compliment
    """
    result = {
        "Length_of_oligo": 0,
        "Complement_seqence": 0,
        "Reverse_complement_seqence": 0,
        "Tm_value": 0,
        "GC_contents": 0,
    }
    dna = Seq(target_dna)  # set biopython seq type
    result["GC_contents"] = "{:.2f} %".format(gc_fraction(dna))
    result["Tm_value"] = MeltingTemp.Tm_Wallace(dna)
    result["Complement_seqence"] = str(dna.complement())
    result["Reverse_complement_seqence"] = str(dna.reverse_complement())
    result["Length_of_oligo"] = str(len(dna))

    return result


def dna_translate(target_dna: str) -> Dict[str, str]:
    """
    return should be dict type
    >>> gene.translate(table="Bacterial", to_stop=True)
    Seq('VKKMQSIVLALSLVLVAPMAAQAAEITLVPSVKLQIGDRDNRGYYWDGGHWRDH...HHR')
    """
    dna_seq = Seq(target_dna)
    result = {}
    result["forward_frame1"] = str(dna_seq[0::].translate())
    result["forward_frame2"] = str(dna_seq[1::].translate())
    result["forward_frame3"] = str(dna_seq[2::].translate())
    result["reverse_frame1"] = str(dna_seq[:0:-1].translate())  # reverse frame
    result["reverse_frame2"] = str(dna_seq[:1:-1].translate())
    result["reverse_frame3"] = str(dna_seq[:2:-1].translate())
    return result


def cal_molar(MW: float, Molarunit: float, Volume: float, Volumeunit: float) -> float:
    """
    not necessary function
    """
    return MW * Molarunit * Volume * Volumeunit


def translate(seq: str) -> str:
    table = {
        "ATA": "I",
        "ATC": "I",
        "ATT": "I",
        "ATG": "M",
        "ACA": "T",
        "ACC": "T",
        "ACG": "T",
        "ACT": "T",
        "AAC": "N",
        "AAT": "N",
        "AAA": "K",
        "AAG": "K",
        "AGC": "S",
        "AGT": "S",
        "AGA": "R",
        "AGG": "R",
        "CTA": "L",
        "CTC": "L",
        "CTG": "L",
        "CTT": "L",
        "CCA": "P",
        "CCC": "P",
        "CCG": "P",
        "CCT": "P",
        "CAC": "H",
        "CAT": "H",
        "CAA": "Q",
        "CAG": "Q",
        "CGA": "R",
        "CGC": "R",
        "CGG": "R",
        "CGT": "R",
        "GTA": "V",
        "GTC": "V",
        "GTG": "V",
        "GTT": "V",
        "GCA": "A",
        "GCC": "A",
        "GCG": "A",
        "GCT": "A",
        "GAC": "D",
        "GAT": "D",
        "GAA": "E",
        "GAG": "E",
        "GGA": "G",
        "GGC": "G",
        "GGG": "G",
        "GGT": "G",
        "TCA": "S",
        "TCC": "S",
        "TCG": "S",
        "TCT": "S",
        "TTC": "F",
        "TTT": "F",
        "TTA": "L",
        "TTG": "L",
        "TAC": "Y",
        "TAT": "Y",
        "TAA": "*",
        "TAG": "*",
        "TGC": "C",
        "TGT": "C",
        "TGA": "*",
        "TGG": "W",
    }
    protein = ""
    if len(seq) % 3 == 0:
        for i in range(0, len(seq), 3):
            codon = seq[i : i + 3]
            protein += table[codon]
    return protein
