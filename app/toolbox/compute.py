# from Bio import pairwise2 # deprecated
from Bio.Align import PairwiseAligner, Alignments, Alignment # Added Alignments, Alignment

from Bio.Seq import Seq

# from Bio.Alphabet import IUPAC
from Bio.SeqRecord import SeqRecord
from Bio.SeqUtils import gc_fraction, MeltingTemp
from typing import Dict, Generator, List, Tuple, Optional, Any, Union


def convert_unit(value: float, unit: str) -> str:
    """
    Converts a numeric value to a string representation with an appropriate
    SI prefix (milli, micro, nano) if the value is small.

    Args:
        value (float): The numeric value to convert.
        unit (str): The base unit (e.g., "g", "L", "mol").

    Returns:
        str: A string representation of the value with SI prefix and unit.
    """
    if value == 0: # Handle zero separately to avoid issues with log or very small numbers
        return f"0.000 {unit}"
    if value >= 1 or value <= -1 : # For values >= 1 or <= -1, or if no prefix is suitable below
         return f"{value:.3f} {unit}"
    elif value <= 0.001 and value > 0.000001: # milli
        return f"{value * 1000:.3f} m{unit}"
    elif value <= 0.000001 and value > 0.000000001: # micro
        return f"{value * 1000000:.3f} u{unit}"
    elif value <= 0.000000001: # nano
        return f"{value * 1000000000:.3f} n{unit}"
    else: # Default for very small positive numbers not fitting nano, or other cases
        return f"{value:.3f} {unit}"


BrothRecipe = Dict[str, float] # Type alias for broth recipes

BROTH_RECIPES: Dict[int, BrothRecipe] = {
    1: {"NaCl": 10, "Tryptone": 10, "Yeast extract": 5},  # dict_LB
    2: {"NaCl": 10, "Tryptone": 10, "Yeast extract": 5, "Agar": 15},  # dict_LB_agar
    3: {"Tryptone": 30, "Yeast extract": 20, "MOPS": 10, "5N NaOH": 4},  # dict_SB (Note: MOPS and NaOH might be g/L or other units)
    4: {"NaCl": 0.5, "Tryptone": 20, "Yeast extract": 5, "MgSO4": 0.5},  # dict_SOB, NaCl was 5, common recipes show 0.5g/L
    5: {"NaCl": 5, "Tryptone": 16, "Yeast extract": 10},  # dict_2xYT
    6: {"NaCl": 5, "Tryptone": 16, "Yeast extract": 10, "Glucose": 18},  # dict_2xYT_GA
}
DEFAULT_BROTH_RECIPE: BrothRecipe = {"ingredient1": 100.0, "ingredient2": 10.0, "ingredient3": 1.0}


def broth_maker(broth_type_id: int, volume: float) -> Dict[str, float]:
    """
    Calculates ingredient amounts for a given broth type and volume.
    Ingredients are typically in g/L, so final amounts are in grams if volume is in Liters.
    """
    # Get the base recipe, defaulting if broth_type_id is unknown
    base_recipe: BrothRecipe = BROTH_RECIPES.get(broth_type_id, DEFAULT_BROTH_RECIPE.copy())
    
    # Create a new dictionary for the result to avoid modifying the original recipes
    # and ensure all values are float
    calculated_recipe: Dict[str, float] = {
        ingredient: amount * volume for ingredient, amount in base_recipe.items()
    }
    return calculated_recipe


def read_fasta(fasta_content: str) -> Generator[Tuple[str, str], None, None]: # Renamed fp to fasta_content
    name: Optional[str] = None
    seq_parts: List[str] = []
    for line in fasta_content.splitlines(): # Use splitlines to handle different line endings
        line = line.rstrip() # Remove trailing whitespace
        if line.startswith(">"):
            if name is not None: # Check 'name is not None' instead of just 'if name:'
                yield (name, "".join(seq_parts))
            name = line[1:] # Remove '>'
            seq_parts = []
        else:
            if name is not None: # Only append sequence parts if a name has been encountered
                seq_parts.append(line)
    if name is not None: # Yield the last sequence
        yield (name, "".join(seq_parts))


def multi_record(fasta_generator: Generator[Tuple[str, str], None, None]) -> List[SeqRecord]: # Renamed x
    result: List[SeqRecord] = []
    for name, seq_str in fasta_generator: # Renamed seq to seq_str for clarity
        result.append(SeqRecord(Seq(seq_str), id=name))
    return result


def dna_alignment(target_seq: str, query_seq: str) -> Dict[str, str]:
    """
    Read template Fasta file: should be ATG to TAG
    """
    """
    Performs DNA and protein alignments of query sequences against a target sequence.
    target_seq: A string which can be a raw sequence or a single FASTA formatted sequence.
    query_seq: A string containing one or more FASTA formatted sequences.
    """
    target_name_parsed: Optional[str] = None
    target_seq_parts: List[str] = []
    for line in target_seq.splitlines(): # Use splitlines
        line = line.rstrip()
        if line.startswith(">"):
            if target_name_parsed is not None: # Only one sequence expected in target_seq
                # Or raise error if multiple > found
                break 
            target_name_parsed = line[1:]
        else:
            if target_name_parsed is not None: # Only append if a header was found
                 target_seq_parts.append(line)
            # If no ">" header, treat target_seq as a raw sequence string
            elif not target_name_parsed and not line.startswith(">"): 
                target_seq_parts.append(target_seq) # Treat whole thing as sequence
                break # And stop further line processing

    parsed_target_dna_str = "".join(target_seq_parts)
    if not parsed_target_dna_str:
        # Handle empty target sequence string if necessary
        return {"error": "Empty target sequence provided"}

    target_dna_id = target_name_parsed if target_name_parsed else "target_dna" # Use the parsed name or a default
    target_dna_seq_obj: Seq = Seq(parsed_target_dna_str.upper()) # Ensure uppercase for consistency
    target_protein_seq: Seq = target_dna_seq_obj.translate(to_stop=True) # Translate once

    align_result: Dict[str, str] = {}
    
    # Configure DNA aligner (local alignment)
    dna_aligner = PairwiseAligner()
    dna_aligner.mode = 'local'
    dna_aligner.match_score = 2
    dna_aligner.mismatch_score = -3
    # Assuming symmetric gap penalties from original code (open=-2, extend=-2)
    dna_aligner.open_gap_score = -2 
    dna_aligner.extend_gap_score = -2

    # Configure Protein aligner (local alignment)
    # Typically, protein alignments use substitution matrices (e.g., BLOSUM62)
    # and different gap penalties. The original used same scores for DNA and protein.
    protein_aligner = PairwiseAligner()
    protein_aligner.mode = 'local'
    protein_aligner.match_score = 2 # Or use a substitution matrix
    protein_aligner.mismatch_score = -3
    protein_aligner.open_gap_score = -2
    protein_aligner.extend_gap_score = -2
    # Example for BLOSUM62:
    # from Bio.Align import substitution_matrices
    # protein_aligner.substitution_matrix = substitution_matrices.load("BLOSUM62")
    # protein_aligner.open_gap_score = -11 # Common for BLOSUM62
    # protein_aligner.extend_gap_score = -1 # Common for BLOSUM62


    for seq_record in multi_record(read_fasta(query_seq)):
        query_dna_seq: Seq = seq_record.seq.upper() # Ensure uppercase, type hint

        # DNA alignment (forward strand)
        alignments_dna: Alignments = dna_aligner.align(query_dna_seq, target_dna_seq_obj)
        if alignments_dna:
            # Assuming we want the first/best alignment
            first_alignment_dna: Alignment = alignments_dna[0]
            align_result[f"{seq_record.id}: DNA alignment"] = str(first_alignment_dna)
        else:
            align_result[f"{seq_record.id}: DNA alignment"] = "No alignment found"

        # DNA alignment (reverse complement strand)
        query_rev_comp_dna_seq: Seq = query_dna_seq.reverse_complement()
        alignments_rev_dna: Alignments = dna_aligner.align(query_rev_comp_dna_seq, target_dna_seq_obj)
        if alignments_rev_dna:
            first_alignment_rev_dna: Alignment = alignments_rev_dna[0]
            align_result[f"{seq_record.id}: DNA alignment_rev"] = str(first_alignment_rev_dna)
        else:
            align_result[f"{seq_record.id}: DNA alignment_rev"] = "No alignment found for reverse complement"

        # Protein alignments for 6 frames
        # Using a list of tuples: (DNA sequence for frame, frame_label)
        potential_dna_frames: List[Tuple[Seq, str]] = [
            (query_dna_seq, "fwd1"),
            (query_dna_seq[1:], "fwd2"),
            (query_dna_seq[2:], "fwd3"),
            (query_rev_comp_dna_seq, "rev1 (rc)"), # rc = reverse complement
            (query_rev_comp_dna_seq[1:], "rev2 (rc)"),
            (query_rev_comp_dna_seq[2:], "rev3 (rc)"),
        ]
        
        for frame_dna, frame_label in potential_dna_frames:
            try:
                # Ensure frame_dna has length multiple of 3 for clean translation,
                # though Biopython's translate handles partial codons by default (may need specific options).
                # For robust frame translation, trim to multiple of 3:
                # if len(frame_dna) < 3: continue
                # trimmed_frame_dna = frame_dna[: (len(frame_dna) // 3) * 3]
                # if not trimmed_frame_dna: continue
                # protein_frame = trimmed_frame_dna.translate(to_stop=True)
                
                protein_frame: Seq = frame_dna.translate(to_stop=True) # Translate the (potentially partial) frame DNA
                
                if not protein_frame: # Skip if translation is empty or only "*"
                    align_result[f"{seq_record.id}: Protein align_{frame_label}"] = "Empty translation product"
                    continue

                alignments_protein: Alignments = protein_aligner.align(protein_frame, target_protein_seq)
                if alignments_protein:
                    first_alignment_protein: Alignment = alignments_protein[0]
                    align_result[f"{seq_record.id}: Protein align_{frame_label}"] = str(first_alignment_protein)
                else:
                    align_result[f"{seq_record.id}: Protein align_{frame_label}"] = "No protein alignment found"
            except Exception as e: # Catch specific Biopython exceptions if known, e.g., TranslationError
                align_result[f"{seq_record.id}: Protein align_{frame_label}"] = f"Error: {e}"
                
    return align_result


def dna_oligo_analysis(dna_sequence_str: str) -> Dict[str, Union[str, float, int]]: # Renamed, refined return type
    """
    Provides GC content, Tm, complement, reverse complement, and length for a DNA oligo.
    """
    # Initialize with types that match expected output values after processing
    result: Dict[str, Union[str, float, int]] = {
        "Length_of_oligo": 0, # Will be int
        "Complement_seqence": "", # Will be str
        "Reverse_complement_seqence": "", # Will be str
        "Tm_value": 0.0, # Will be float
        "GC_contents": "0.00 %", # Will be str formatted
    }
    if not dna_sequence_str: # Handle empty input
        result["error"] = "Empty DNA sequence provided."
        return result

    dna: Seq = Seq(dna_sequence_str.upper())  # Convert to Seq, ensure uppercase for Biopython functions
    
    # Filter out non-DNA characters for calculations if necessary, or rely on Biopython's handling
    # For example, dna = Seq("".join(filter(lambda x: x in "ATGC", dna_sequence_str.upper())))

    result["GC_contents"] = f"{gc_fraction(dna) * 100:.2f} %" # gc_fraction returns float 0-1
    result["Tm_value"] = float(MeltingTemp.Tm_Wallace(dna)) # Ensure float
    result["Complement_seqence"] = str(dna.complement())
    result["Reverse_complement_seqence"] = str(dna.reverse_complement())
    result["Length_of_oligo"] = len(dna) # int

    return result


def dna_translate(dna_sequence_str: str) -> Dict[str, str]: # Renamed
    """
    Translates a DNA sequence into protein sequences for all six reading frames.
    Example from Biopython: gene.translate(table="Bacterial", to_stop=True)
    """
    if not dna_sequence_str: # Handle empty input
        return {f"frame_{i+1}": "Empty DNA sequence provided" for i in range(6)}

    dna_seq: Seq = Seq(dna_sequence_str.upper()) # Convert to Seq, ensure uppercase
    result: Dict[str, str] = {}
    
    # Forward frames
    result["forward_frame1"] = str(dna_seq.translate(to_stop=True))
    result["forward_frame2"] = str(dna_seq[1:].translate(to_stop=True))
    result["forward_frame3"] = str(dna_seq[2:].translate(to_stop=True))
    
    # Reverse complement frames
    rev_comp_dna_seq = dna_seq.reverse_complement()
    result["reverse_frame1"] = str(rev_comp_dna_seq.translate(to_stop=True))
    result["reverse_frame2"] = str(rev_comp_dna_seq[1:].translate(to_stop=True))
    result["reverse_frame3"] = str(rev_comp_dna_seq[2:].translate(to_stop=True))
    
    return result


def cal_molar(mw: float, molar_concentration: float, volume_l: float) -> float: # Renamed parameters for clarity
    """
    Calculates the mass in grams required to achieve a given molar concentration in a given volume.
    Args:
        mw (float): Molecular Weight (g/mol).
        molar_concentration (float): Desired molar concentration (mol/L or M).
        volume_l (float): Desired volume (L).
    Returns:
        float: Mass in grams.
    """
    # Original params Molarunit, Volumeunit were confusing. Assuming standard units.
    # Mass (g) = MW (g/mol) * Molar Concentration (mol/L) * Volume (L)
    return mw * molar_concentration * volume_l


# Removed the manual translate function as it's redundant with Biopython's Seq.translate(),
# which is already used in dna_translate() and dna_alignment(), and handles more cases correctly.
