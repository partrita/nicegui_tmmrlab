from nicegui import APIRouter, ui

import theme
from .compute import (
    translate,
    convert_unit,
    dna_oligo_analysis,
    dna_translate,
)


def is_valid_dna(sequence):
    seq = sequence.upper()
    return len(seq) == (
        seq.count("T") + seq.count("C") + seq.count("A") + seq.count("G")
    )


# Views
router = APIRouter(prefix="/toolbox")


@router.page("/")
def example_page():
    with theme.frame("Work in progress"):
        ui.label("Biology toolbox").classes("text-h4 text-grey-8")
        ui.link(f"더하기", f"/toolbox/sum").classes("text-xl text-grey-8")
        ui.link(f"곱하기", f"/toolbox/multi").classes("text-xl text-grey-8")
        ui.link(f"버퍼 계산기", f"/toolbox/buffer").classes("text-xl text-grey-8")
        ui.link(f"단백질 변환기", f"/toolbox/translation").classes("text-xl text-grey-8")


@router.page("/sum", dark=False)
def cal_sum():
    with theme.frame(f"sum calculator"):
        ui.label(f"sum calculator").classes("text-h4 text-grey-8")
        ui.label("숫자 2개를 더하기")
        result = ui.label("결과: ").classes("text-h4")
        value1 = ui.number(
            label="숫자1",
            value=1.0,
            format="%.2f",
            on_change=lambda e: result.set_text(f"{e.value + value2.value}"),
        )
        value2 = ui.number(
            label="숫자2",
            value=1.0,
            format="%.2f",
            on_change=lambda e: result.set_text(f"{e.value + value1.value}"),
        )
        ui.link("뒤로가기", router.prefix).classes("text-sm text-grey-8")


@router.page("/multi", dark=False)
def cal_multi() -> None:
    with theme.frame(f"multiply calculator"):
        ui.label(f"multiply calculator").classes("text-h4 text-grey-8")
        ui.label("숫자 2개를 곱하기")
        result = ui.label("결과: ").classes("text-h4")
        value1 = ui.number(
            label="숫자1",
            value=1.0,
            format="%.2f",
            on_change=lambda e: result.set_text(f"{e.value * value2.value}"),
        )
        value2 = ui.number(
            label="숫자2",
            value=1.0,
            format="%.2f",
            on_change=lambda e: result.set_text(f"{e.value * value1.value}"),
        )
        ui.link("뒤로가기", router.prefix).classes("text-sm text-grey-8")


@router.page("/buffer", dark=False)
def cal_buffer() -> None:
    with theme.frame(f"Buffer calculator"):
        ui.label(f"Buffer calculator").classes("text-h4 text-grey-8")
        ui.label("필요한 농도의 용액을 만들기 위한 시약 양(g)")
        result = ui.label("필요한 시약의 양(g): ").classes("text-h4")
        volume = ui.number(
            label="필요한 부피(L)",
            value=1.0,
            format="%.2f",
            on_change=lambda e: result.set_text(f"{mw.value * molar.value / e.value}"),
            validation={"Input needs to bigger than 0": lambda value: value > 0},
        )
        molar = ui.number(
            label="필요한 농도(M)",
            value=1.0,
            format="%.2f",
            on_change=lambda e: result.set_text(f"{e.value * mw.value / volume.value}"),
            validation={"Input needs to bigger than 0": lambda value: value > 0},
        )
        mw = ui.number(
            label="시약의 분자량",
            value=1.0,
            format="%.2f",
            on_change=lambda e: result.set_text(
                f"{e.value * molar.value / volume.value}"
            ),
            validation={"Input needs to bigger than 0": lambda value: value > 0},
        )
        ui.link("뒤로가기", router.prefix).classes("text-sm text-grey-8")


@router.page("/translation", dark=False)
def dna_translate() -> None:
    with theme.frame(f"Dna translator"):
        ui.label(f"DNA translate").classes("text-h4 text-grey-8")
        ui.label("DNA 서열을 단백질 서열로 변환, 종결코돈은 '*'로 표기")
        ui.textarea(
            label="DNA sequence",
            placeholder="start typing",
            on_change=lambda e: result.set_text(translate(e.value.upper())),
            validation={
                "Input needs to DNA sequence": lambda value: is_valid_dna(value)
            },
        ).classes("w-96")
        result = ui.label("").classes("text-sm")


# def index(request):
#     tools_dict = {
#         "버퍼 몰농도 계산기": [
#             reverse("tools:buffer"),
#             "원하는 몰농도의 버퍼를 만들기 위한 시약의 양을 계산하기",
#         ],
#         "버퍼 희석 계산기": [
#             reverse("tools:buffermix"),
#             "버퍼의 희석 배수를 계산하기",
#         ],
#         "단백질 몰농도 계산기": [
#             reverse("tools:molar"),
#             "단백질 농도를 몰 농도로 변환하기",
#         ],
#         "Flowrate 계산기": [
#             reverse("tools:flowrate"),
#             "컬럼에 지나가는 용매의 속도를 계산하기",
#         ],
#         "Linear flow 계산기": [
#             reverse("tools:linearflow"),
#             "컬럼에 지나가는 샘플의 등속 속도를 계산하기",
#         ],
#         "Residence time 계산기": [
#             reverse("tools:residencetime"),
#             "컬럼에 용매가 머무르는 시간을 계산하기",
#         ],
#         "올리고 계산기": [
#             reverse("tools:oligo"),
#             "짧은 DNA 서열의 Tm 값을 계산하고 reverse compliment 서열 만들기",
#         ],
#         "DNA서열 번역기": [
#             reverse("tools:translate"),
#             "DNA 서열을 아미노산 서열로 변환하기",
#         ],
#         # "DNA 서열 맞춰보기": [
#         #     reverse("tools:molar"),
#         #     "두 DNA 서열을 비교하기",
#         # ],
#     }
#     return render(
#         request,
#         "tools/tool_list.html",
#         {"tools": tools_dict},
#     )


# def stock_buffer(request):
#     name = "버퍼 제조 계산기"
#     about = ""
#     result = None
#     if request.method == "POST":
#         form = StockBufferForm(request.POST)
#         if form.is_valid():
#             form_data = form.save(commit=False)
#             result = (
#                 form_data.Mw
#                 * form_data.Molar
#                 * form_data.MolarUnit
#                 * form_data.Volume
#                 * form_data.VolumeUnit
#             )
#             result = convert_unit(result, "g")

#     else:
#         form = StockBufferForm()
#     return render(
#         request,
#         "tools/tool_detail.html",
#         {
#             "form": form,
#             "result": result,
#             "name": name,
#             "about": about,
#         },
#     )


# def buffer_mix(request):
#     name = "버퍼 희석 계산기"
#     about = ""
#     result = None
#     if request.method == "POST":
#         form = BufferMixForm(request.POST)
#         if form.is_valid():
#             form_data = form.save(commit=False)
#             result = (
#                 form_data.Molar2
#                 * form_data.MolarUnit2
#                 * form_data.Volume
#                 * form_data.VolumeUnit
#             ) / (form_data.Molar1 * form_data.MolarUnit1)
#             result = convert_unit(result, "L")

#     else:
#         form = BufferMixForm()
#     return render(
#         request,
#         "tools/tool_detail.html",
#         {
#             "form": form,
#             "result": result,
#             "name": name,
#             "about": about,
#         },
#     )


# def molar_concentration(request):
#     name = "단백질 몰농도 계산기"
#     about = "단백질 농도를 몰 농도로 변환해 줍니다. 적어도 단백질의 크기는 알고 있어야 합니다."
#     result = None
#     if request.method == "POST":
#         form = MolarConcentrationForm(request.POST)
#         if form.is_valid():
#             form_data = form.save(commit=False)
#             result = (form_data.Amount * form_data.AmountUnit) / (
#                 (form_data.Mw * 1000) * (form_data.Volume * form_data.VolumeUnit)
#             )
#             result = convert_unit(result, "M")
#     else:
#         form = MolarConcentrationForm()
#     return render(
#         request,
#         "tools/tool_detail.html",
#         {
#             "form": form,
#             "result": result,
#             "name": name,
#             "about": about,
#         },
#     )


# def flowrate(request):
#     name = "Flowrate 계산기"
#     about = "AKTA에 사용되는 chromatography colum의 flow rate를 계산한다."
#     form = FlowrateForm()
#     result = None
#     if request.method == "POST":
#         form = FlowrateForm(request.POST)
#         if form.is_valid():
#             form_data = form.save(commit=False)
#             result = (
#                 (form_data.linearflow)
#                 / 60.0
#                 * (math.pi * (form_data.diameter) ** 2)
#                 / 4.0
#             )
#             result = f"{result:.3f} ml/min"
#     else:
#         form = FlowrateForm()
#     return render(
#         request,
#         "tools/tool_detail.html",
#         {
#             "form": form,
#             "result": result,
#             "name": name,
#             "about": about,
#         },
#     )


# def linearflow(request):
#     name = "Linear flow 계산기"
#     about = "AKTA에 사용되는 chromatography colum의 flow rate를 계산한다."
#     form = LinearflowForm()
#     result = None
#     if request.method == "POST":
#         form = LinearflowForm(request.POST)
#         if form.is_valid():
#             form_data = form.save(commit=False)
#             result = (
#                 form_data.volumeflow * 60.0 * 4 / (math.pi * (form_data.diameter) ** 2)
#             )
#             result = f"{result:.3f} cm/h"
#     else:
#         form = LinearflowForm()
#     return render(
#         request,
#         "tools/tool_detail.html",
#         {
#             "form": form,
#             "result": result,
#             "name": name,
#             "about": about,
#         },
#     )


# def residencetime(request):
#     name = "Residence time 계산기"
#     form = ResiencetimeForm()
#     result = None
#     if request.method == "POST":
#         form = ResiencetimeForm(request.POST)
#         if form.is_valid():
#             form_data = form.save(commit=False)
#             result = (form_data.bedhight / form_data.linearflow) * 60.0
#             result = f"{result:.3f} min"
#     else:
#         form = ResiencetimeForm()
#     return render(
#         request,
#         "tools/tool_detail.html",
#         {
#             "form": form,
#             "result": result,
#             "name": name,
#         },
#     )


# def oligo(request):
#     name = "Oligo 계산기"
#     about = "Primer를 만들때 필요한 정보를 계산해줍니다."
#     form = OligoForm()
#     result = None
#     if request.method == "POST":
#         form = OligoForm(request.POST)
#         if form.is_valid():
#             form_data = form.save(commit=False)
#             dna = "".join(form_data.query_seq.split())
#             result = dna_oligo_analysis(dna)
#     else:
#         form = OligoForm()
#     return render(
#         request,
#         "tools/cal_DNA.html",
#         {
#             "form": form,
#             "result": result,
#             "name": name,
#             "about": about,
#         },
#     )


# def translate(request):
#     name = "DNA 번역기"
#     about = "앞으로 뒤로 모든 가능한 단백질 서열로 번역하기"
#     form = TranslateForm()
#     result = None
#     if request.method == "POST":
#         form = TranslateForm(request.POST)
#         if form.is_valid():
#             form_data = form.save(commit=False)
#             dna = "".join(form_data.query_seq.split())
#             result = dna_translate(dna)
#     else:
#         form = TranslateForm()
#     return render(
#         request,
#         "tools/cal_DNA.html",
#         {
#             "form": form,
#             "result": result,
#             "name": name,
#             "about": about,
#         },
#     )


# @app.route('/oligo', methods=['GET', 'POST'])
# def oligo():
#     form = OligoForm()
#     result = None
#     if form.validate_on_submit():
#         dna = ''.join(form.target_seq.data.split())
#         result = Oligo(dna)
#     return render_template(
#         'cal_oligo.html', form=form, result=result, title='Oligo tool_detail')
#
# @app.route('/translate', methods=['GET', 'POST'])
# def trans():
#     form = TranslateForm()
#     result = None
#     if form.validate_on_submit():
#         dna = ''.join(form.target_seq.data.split())
#         result = Translate(dna)
#     return render_template(
#         'cal_translate.html',
#         form=form,
#         result=result,
#         title='Protein Translator')
#
# @app.route('/alignment', methods=['GET', 'POST'])
# def alignment():
#     form = AlignmentForm()
#     result = None
#     if form.validate_on_submit():
#         # target = ''.join(form.target_seq.data.split())
#         target = form.target_seq.data
#         # query = ''.join(form.query_seq.data.split())
#         query = form.query_seq.data
#         result = Alignment(target, query)
#     return render_template(
#         'seq_alignment.html',
#         title='All in one alignment',
#         form=form,
#         result=result)

# TODO

# 1. 단백질 농도 계산: a260 값과 단백질 서열을 입력하면, ex-coeff 값을 계산해서 농도를 알려줌
# 2. 샘플 로딩 계산: 정제에 사용될 샘플의 양과 부피를 계산합니다. 이는 정제 프로세스의 최적화 및 샘플 손실을 최소화하는 데 도움이 됩니다.
# 3. 통계 분석: 실험 결과의 유의성을 평가하기 위해 통계 분석을 수행합니다. 대표적으로 평균, 표준 편차, t-검정 등이 있습니다.
# 분자 생물학 계산: 분자 생물학 실험에서는 DNA, RNA, 단백질 등의 분자량, 용량, 농도 등을 계산합니다. 대표적으로 DNA 양 계산, PCR 계산, Western blot 계산 등이 있습니다.
# 4. pH 계산: pH는 단백질의 안정성 및 활성에 영향을 미치는 중요한 요소입니다. pH를 조절하여 단백질 안정성을 유지하고 적절한 활성을 유지할 수 있습니다.
# 샘플의 분자량 계산: 분리 기술에 따라 샘플의 분자량을 계산합니다. 이는 단백질의 순도와 활성을 평가하는 데 도움이 됩니다.
