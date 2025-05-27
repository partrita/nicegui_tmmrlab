# TODO (from original file, keep for now)
# 1. 단백질 농도 계산: a260 값과 단백질 서열을 입력하면, ex-coeff 값을 계산해서 농도를 알려줌
# 2. 샘플 로딩 계산: 정제에 사용될 샘플의 양과 부피를 계산합니다. 이는 정제 프로세스의 최적화 및 샘플 손실을 최소화하는 데 도움이 됩니다.
# 3. 통계 분석: 실험 결과의 유의성을 평가하기 위해 통계 분석을 수행합니다. 대표적으로 평균, 표준 편차, t-검정 등이 있습니다.
# 분자 생물학 계산: 분자 생물학 실험에서는 DNA, RNA, 단백질 등의 분자량, 용량, 농도 등을 계산합니다. 대표적으로 DNA 양 계산, PCR 계산, Western blot 계산 등이 있습니다.
# 4. pH 계산: pH는 단백질의 안정성 및 활성에 영향을 미치는 중요한 요소입니다. pH를 조절하여 단백질 안정성을 유지하고 적절한 활성을 유지할 수 있습니다.
# 샘플의 분자량 계산: 분리 기술에 따라 샘플의 분자량을 계산합니다. 이는 단백질의 순도와 활성을 평가하는 데 도움이 됩니다.
# 참고: https://www.sigmaaldrich.com/KR/ko/support/calculators-and-apps

from nicegui import APIRouter, ui, Tailwind
import theme
import math
from .compute import (
    # translate, # Manual translate function was removed from compute.py
    convert_unit, # This one seems unused in views.py currently.
    dna_oligo_analysis, # This one seems unused in views.py currently.
    dna_translate, # This is the correct function for DNA translation.
)
from typing import Tuple, Any, Dict
from nicegui.elements.label import Label
from nicegui.elements.number import Number
from nicegui.elements.textarea import Textarea as UiTextarea # Aliased
from nicegui.events import ValueChangeEventArguments
from Bio.Seq import Seq # Required for Tm_NN in tm_dna page
from Bio.SeqUtils import MeltingTemp # Required for tm_dna page

# Tailwind style variables
title_tailwind_style = Tailwind().font_weight("extrabold").text_color("blue-600")
desc_tailwind_style = Tailwind().font_weight("normal").text_color("gray-600").font_size("base")
input_tailwind_style = Tailwind().font_weight("bold").text_color("gray-600").font_size("normal")
output_tailwind_style = Tailwind().font_weight("bold").font_size("lg")


# Validator functions
def is_valid_dna(sequence: str) -> bool:
    """Checks if the sequence consists only of A, T, C, G characters."""
    seq_upper: str = sequence.upper()
    if not seq_upper:
        return False # Empty sequence is not valid DNA for most contexts
    return all(c in "ATCG" for c in seq_upper)


def is_valid_protein(sequence: str) -> Tuple[bool, str]:
    """Checks if the sequence consists only of valid amino acid codes."""
    amino_acids_set: set[str] = set("ACDEFGHIKLMNPQRSTVWY")
    seq_upper: str = sequence.upper()

    if not seq_upper:
        return False, "Protein sequence cannot be empty."

    for aa_char in seq_upper:
        if aa_char not in amino_acids_set:
            return False, f"'{aa_char}' is not a valid amino acid code."
    return True, "Valid protein sequence."


# Router definition
router: APIRouter = APIRouter(prefix="/toolbox")


@router.page("/")
def example_page() -> None:
    """Main page for the toolbox, listing available tools."""
    with theme.frame("Toolbox"):
        ui.image("/static/logo_biohacker.png").classes("h-48 w-48 self-center") # Added self-center
        with ui.expansion("Toolbox", icon="science").classes("w-full max-w-md self-center"): # Added max-w, self-center
            with ui.grid(columns=2):
                ui.link(f"더하기 (Sum)", f"/toolbox/sum").tailwind(input_tailwind_style)
                ui.link(f"곱하기 (Multiply)", f"/toolbox/multi").tailwind(input_tailwind_style)
                ui.link(f"버퍼 계산기 (Buffer)", f"/toolbox/cal_buffer").tailwind(input_tailwind_style)
                ui.link(f"버퍼 희석 (Dilution)", f"/toolbox/cal_buffer_dilute").tailwind(input_tailwind_style)
                ui.link(f"단백질 몰농도 (Protein Molarity)", f"/toolbox/cal_protein_mol").tailwind(input_tailwind_style)
                ui.link(f"선형 유속 (Linear Flow)", f"/toolbox/cal_linearflow").tailwind(input_tailwind_style)
                ui.link(f"부피 유속 (Volumetric Flow)", f"/toolbox/cal_flowrate").tailwind(input_tailwind_style)
                ui.link(f"체류 시간 (Residence Time)", f"/toolbox/cal_residence").tailwind(input_tailwind_style)
                ui.link(f"DNA 번역 (Translate DNA)", f"/toolbox/trans_dna").tailwind(input_tailwind_style)
                ui.link(f"DNA Tm 계산 (DNA Tm)", f"/toolbox/tm_dna").tailwind(input_tailwind_style)


# Helper function for calculator page structure (Example of reducing boilerplate)
def create_calculator_ui(title_text: str, result_prefix: str, update_fn: Callable, *inputs: ui.number) -> None:
    """Helper to create common UI for calculators."""
    result_label: Label = ui.label(f"{result_prefix} ").classes("text-h5 text-grey-8")
    for num_input in inputs:
        num_input.on("keydown.enter", update_fn) # Allow enter key to trigger update
        num_input.on_change(update_fn)
    update_fn() # Initial calculation
    return result_label # Though not used by current structure directly


@router.page("/sum", dark=False)
def cal_sum() -> None:
    with theme.frame("더하기 (Sum)"):
        with ui.card().classes("w-96 items-center self-center"): # Added items-center, self-center
            with ui.row().classes("items-center"):
                ui.icon("calculate", color="primary").classes("text-h4")
                ui.label("더하기 계산기").classes("text-h4")
            ui.label("두 숫자를 더합니다.").classes("text-grey-7")
            
            result_label: Label
            value1_input: Number
            value2_input: Number

            def update_result() -> None:
                val1 = value1_input.value if value1_input.value is not None else 0
                val2 = value2_input.value if value2_input.value is not None else 0
                result_label.set_text(f"결과: {val1 + val2:.2f}")

            value1_input = ui.number(label="숫자1", value=1.0, format="%.2f", on_change=update_result)
            value2_input = ui.number(label="숫자2", value=1.0, format="%.2f", on_change=update_result)
            result_label = ui.label().classes("text-h5 text-grey-8 mt-2")
            update_result() # Initial calculation
            
        with ui.link(target=router.prefix).classes("row items-center font-bold mt-4 self-center").style("text-decoration: none"):
            ui.icon("arrow_back").classes("mr-1")
            ui.label("목록으로")


@router.page("/multi", dark=False)
def cal_multi() -> None:
    with theme.frame("곱하기 (Multiply)"):
        with ui.card().classes("w-96 items-center self-center"):
            with ui.row().classes("items-center"):
                ui.icon("calculate", color="primary").classes("text-h4")
                ui.label("곱하기 계산기").classes("text-h4")
            ui.label("두 숫자를 곱합니다.").classes("text-grey-7")

            result_label: Label
            value1_input: Number
            value2_input: Number

            def update_result() -> None:
                val1 = value1_input.value if value1_input.value is not None else 0
                val2 = value2_input.value if value2_input.value is not None else 0
                result_label.set_text(f"결과: {val1 * val2:.2f}")

            value1_input = ui.number(label="숫자1", value=1.0, format="%.2f", on_change=update_result)
            value2_input = ui.number(label="숫자2", value=1.0, format="%.2f", on_change=update_result)
            result_label = ui.label().classes("text-h5 text-grey-8 mt-2")
            update_result()

        with ui.link(target=router.prefix).classes("row items-center font-bold mt-4 self-center").style("text-decoration: none"):
            ui.icon("arrow_back").classes("mr-1")
            ui.label("목록으로")


@router.page("/cal_buffer", dark=False)
def cal_buffer() -> None:
    with theme.frame("버퍼 계산기 (Buffer Calculator)"):
        with ui.card().classes("w-96 items-center self-center"):
            with ui.row().classes("items-center"):
                ui.icon("science", color="primary").classes("text-h4") # Changed icon
                ui.label("버퍼 시약 계산기").classes("text-h4")
            ui.label("원하는 농도의 용액을 만들기 위한 시약 양(g) 계산").classes("text-grey-7")
            ui.markdown("**공식:** `그램 수 = 목표 몰농도 (M) × 시약 분자량 (g/mol) × 목표 부피 (L)`").classes("text-sm")
            
            result_label: Label
            volume_L_input: Number
            molarity_M_input: Number
            mw_g_mol_input: Number

            def update_grams_needed() -> None:
                volume = volume_L_input.value if volume_L_input.value is not None else 0
                molarity = molarity_M_input.value if molarity_M_input.value is not None else 0
                mw = mw_g_mol_input.value if mw_g_mol_input.value is not None else 0
                grams = molarity * mw * volume
                result_label.set_text(f"필요한 시약: {grams:.3f} g")

            volume_L_input = ui.number(label="목표 부피 (L)", value=1.0, format="%.3f", on_change=update_grams_needed, validation={"0보다 커야 합니다": lambda v: v > 0 if v is not None else False})
            molarity_M_input = ui.number(label="목표 몰농도 (M)", value=1.0, format="%.3f", on_change=update_grams_needed, validation={"0보다 커야 합니다": lambda v: v > 0 if v is not None else False})
            mw_g_mol_input = ui.number(label="시약 분자량 (g/mol)", value=58.44, format="%.2f", on_change=update_grams_needed, validation={"0보다 커야 합니다": lambda v: v > 0 if v is not None else False}) # Example MW for NaCl
            result_label = ui.label().classes("text-h5 text-grey-8 mt-2")
            update_grams_needed()

        with ui.link(target=router.prefix).classes("row items-center font-bold mt-4 self-center").style("text-decoration: none"):
            ui.icon("arrow_back").classes("mr-1")
            ui.label("목록으로")


@router.page("/cal_buffer_dilute", dark=False)
def cal_buffer_dilute() -> None:
    with theme.frame("버퍼 희석 계산기 (Dilution Calculator)"):
        with ui.card().classes("w-96 items-center self-center"):
            with ui.row().classes("items-center"):
                ui.icon("opacity", color="primary").classes("text-h4") # Changed icon
                ui.label("버퍼 희석 계산기").classes("text-h4")
            ui.label("Stock 용액으로부터 목표 농도의 용액 만들기").classes("text-grey-7")
            ui.markdown("**공식 (M1V1 = M2V2):** `V1 (Stock 부피) = (M2 × V2) / M1`").classes("text-sm")

            result_label: Label
            m1_stock_molarity_input: Number
            m2_final_molarity_input: Number
            v2_final_volume_input: Number

            def update_stock_volume_needed() -> None:
                m1 = m1_stock_molarity_input.value if m1_stock_molarity_input.value is not None else 0
                m2 = m2_final_molarity_input.value if m2_final_molarity_input.value is not None else 0
                v2 = v2_final_volume_input.value if v2_final_volume_input.value is not None else 0
                
                if m1 == 0:
                    result_label.set_text("Stock 농도(M1)는 0이 될 수 없습니다.")
                    return
                v1 = (m2 * v2) / m1
                result_label.set_text(f"필요한 Stock 용액 부피 (V1): {v1:.4f} L") # Increased precision

            m2_final_molarity_input = ui.number(label="목표 농도 (M2)", value=0.1, format="%.3f", on_change=update_stock_volume_needed, validation={"0보다 크거나 같아야 합니다": lambda v: v >= 0 if v is not None else False})
            v2_final_volume_input = ui.number(label="목표 부피 (V2, L)", value=1.0, format="%.3f", on_change=update_stock_volume_needed, validation={"0보다 커야 합니다": lambda v: v > 0 if v is not None else False})
            m1_stock_molarity_input = ui.number(label="Stock 농도 (M1)", value=1.0, format="%.3f", on_change=update_stock_volume_needed, validation={"0보다 커야 합니다": lambda v: v > 0 if v is not None else False})
            result_label = ui.label().classes("text-h5 text-grey-8 mt-2")
            update_stock_volume_needed()

        with ui.link(target=router.prefix).classes("row items-center font-bold mt-4 self-center").style("text-decoration: none"):
            ui.icon("arrow_back").classes("mr-1")
            ui.label("목록으로")


@router.page("/cal_protein_mol", dark=False)
def cal_protein_mol() -> None:
    with theme.frame("단백질 몰농도 계산기 (Protein Molarity)"):
        with ui.card().classes("w-96 items-center self-center"):
            with ui.row().classes("items-center"):
                ui.icon("local_drink", color="primary").classes("text-h4") # Changed icon
                ui.label("단백질 몰농도 계산기").classes("text-h4")
            ui.label("단백질 농도(mg/ml)를 몰 농도(mM)로 변환합니다.").classes("text-grey-7")
            ui.markdown("**공식:** `몰농도 (mM) = (농도 (mg/mL) / 분자량 (kDa)) × 1` (단위 변환 결과)").classes("text-sm") # Simplified display of conversion

            result_label: Label
            conc_mg_ml_input: Number
            mw_kda_input: Number

            def update_protein_molarity() -> None:
                conc_mg_ml = conc_mg_ml_input.value if conc_mg_ml_input.value is not None else 0
                mw_kda = mw_kda_input.value if mw_kda_input.value is not None else 0

                if mw_kda == 0:
                    result_label.set_text("분자량 (kDa)은 0이 될 수 없습니다.")
                    return
                
                # mg/mL is equivalent to g/L. kDa is 1000 g/mol.
                # Molarity (M) = (conc (g/L)) / (MW (g/mol))
                # Molarity (mM) = Molarity (M) * 1000
                # Molarity (mM) = (conc_mg_ml / (mw_kda * 1000)) * 1000 = conc_mg_ml / mw_kda
                molarity_mM = conc_mg_ml / mw_kda
                result_label.set_text(f"단백질 농도: {molarity_mM:.3f} mM")

            conc_mg_ml_input = ui.number(label="단백질 농도 (mg/ml)", value=1.0, format="%.2f", on_change=update_protein_molarity, validation={"0보다 크거나 같아야 합니다": lambda v: v >= 0 if v is not None else False})
            mw_kda_input = ui.number(label="단백질 분자량 (kDa)", value=50.0, format="%.1f", on_change=update_protein_molarity, validation={"0보다 커야 합니다": lambda v: v > 0 if v is not None else False})
            result_label = ui.label().classes("text-h5 text-grey-8 mt-2")
            update_protein_molarity()

        with ui.link(target=router.prefix).classes("row items-center font-bold mt-4 self-center").style("text-decoration: none"):
            ui.icon("arrow_back").classes("mr-1")
            ui.label("목록으로")


@router.page("/cal_linearflow", dark=False)
def cal_linearflow() -> None:
    with theme.frame("선형 유속 계산기 (Linear Flow Rate)"):
        with ui.card().classes("w-96 items-center self-center"):
            with ui.row().classes("items-center"):
                ui.icon("speed", color="primary").classes("text-h4") # Changed icon
                ui.label("선형 유속 계산기").classes("text-h4")
            ui.label("부피 유속으로부터 선형 유속(cm/h)을 계산합니다.").classes("text-grey-7")
            ui.markdown("**공식:** `선형유속(cm/h) = (부피유속(mL/min) × 60) / (π × (컬럼반지름(cm))^2)`").classes("text-sm")
            
            result_label: Label
            vol_flow_ml_min_input: Number
            diameter_cm_input: Number

            def update_linear_flow_rate() -> None:
                vol_flow = vol_flow_ml_min_input.value if vol_flow_ml_min_input.value is not None else 0
                diameter = diameter_cm_input.value if diameter_cm_input.value is not None else 0

                if diameter == 0:
                    result_label.set_text("컬럼 지름은 0이 될 수 없습니다.")
                    return
                
                radius_cm = diameter / 2
                cross_sectional_area_cm2 = math.pi * (radius_cm ** 2)
                if cross_sectional_area_cm2 == 0: # Should be caught by diameter check, but good for safety
                    result_label.set_text("컬럼 단면적이 0입니다.")
                    return
                
                linear_flow_cm_h = (vol_flow * 60) / cross_sectional_area_cm2
                result_label.set_text(f"선형 유속: {linear_flow_cm_h:.2f} cm/h")

            vol_flow_ml_min_input = ui.number(label="부피 유속 (mL/min)", value=1.0, format="%.2f", on_change=update_linear_flow_rate, validation={"0보다 크거나 같아야 합니다": lambda v: v >= 0 if v is not None else False})
            diameter_cm_input = ui.number(label="컬럼 지름 (cm)", value=1.0, format="%.2f", on_change=update_linear_flow_rate, validation={"0보다 커야 합니다": lambda v: v > 0 if v is not None else False})
            result_label = ui.label().classes("text-h5 text-grey-8 mt-2")
            update_linear_flow_rate()

        with ui.link(target=router.prefix).classes("row items-center font-bold mt-4 self-center").style("text-decoration: none"):
            ui.icon("arrow_back").classes("mr-1")
            ui.label("목록으로")


@router.page("/cal_flowrate", dark=False)
def cal_flowrate() -> None:
    with theme.frame("부피 유속 계산기 (Volumetric Flow Rate)"):
        with ui.card().classes("w-96 items-center self-center"):
            with ui.row().classes("items-center"):
                ui.icon("thermostat", color="primary").classes("text-h4") # Changed icon
                ui.label("부피 유속 계산기").classes("text-h4")
            ui.label("선형 유속으로부터 부피 유속(mL/min)을 계산합니다.").classes("text-grey-7")
            ui.markdown("**공식:** `부피유속(mL/min) = (선형유속(cm/h) × π × (컬럼반지름(cm))^2) / 60`").classes("text-sm")

            result_label: Label
            linear_flow_cm_h_input: Number
            diameter_cm_input: Number

            def update_volumetric_flow_rate() -> None:
                linear_flow = linear_flow_cm_h_input.value if linear_flow_cm_h_input.value is not None else 0
                diameter = diameter_cm_input.value if diameter_cm_input.value is not None else 0
                
                radius_cm = diameter / 2
                cross_sectional_area_cm2 = math.pi * (radius_cm ** 2)
                volumetric_flow_ml_min = (linear_flow * cross_sectional_area_cm2) / 60
                result_label.set_text(f"부피 유속: {volumetric_flow_ml_min:.2f} mL/min")

            linear_flow_cm_h_input = ui.number(label="선형 유속 (cm/h)", value=100.0, format="%.2f", on_change=update_volumetric_flow_rate, validation={"0보다 크거나 같아야 합니다": lambda v: v >= 0 if v is not None else False})
            diameter_cm_input = ui.number(label="컬럼 지름 (cm)", value=1.0, format="%.2f", on_change=update_volumetric_flow_rate, validation={"0보다 커야 합니다": lambda v: v > 0 if v is not None else False})
            result_label = ui.label().classes("text-h5 text-grey-8 mt-2")
            update_volumetric_flow_rate()

        with ui.link(target=router.prefix).classes("row items-center font-bold mt-4 self-center").style("text-decoration: none"):
            ui.icon("arrow_back").classes("mr-1")
            ui.label("목록으로")


@router.page("/cal_residence", dark=False)
def cal_residence() -> None:
    with theme.frame("체류 시간 계산기 (Residence Time)"):
        with ui.card().classes("w-96 items-center self-center"):
            with ui.row().classes("items-center"):
                ui.icon("hourglass_empty", color="primary").classes("text-h4") # Changed icon
                ui.label("체류 시간 계산기").classes("text-h4")
            ui.label("컬럼 내 용매의 체류 시간을 계산합니다.").classes("text-grey-7")
            ui.markdown("**공식:** `체류시간(min) = 컬럼길이(cm) / 선형유속(cm/h) × 60`").classes("text-sm")

            result_label: Label
            bed_height_cm_input: Number
            linear_flow_cm_h_input: Number # Renamed from flowrate

            def update_residence_time() -> None:
                bed_height = bed_height_cm_input.value if bed_height_cm_input.value is not None else 0
                linear_flow = linear_flow_cm_h_input.value if linear_flow_cm_h_input.value is not None else 0

                if linear_flow == 0:
                    result_label.set_text("선형 유속은 0이 될 수 없습니다.")
                    return
                
                residence_time_min = (bed_height / linear_flow) * 60
                result_label.set_text(f"체류 시간: {residence_time_min:.2f} min")

            bed_height_cm_input = ui.number(label="컬럼 길이 (cm)", value=10.0, format="%.2f", on_change=update_residence_time, validation={"0보다 커야 합니다": lambda v: v > 0 if v is not None else False})
            linear_flow_cm_h_input = ui.number(label="선형 유속 (cm/h)", value=100.0, format="%.2f", on_change=update_residence_time, validation={"0보다 크거나 같아야 합니다": lambda v: v >= 0 if v is not None else False})
            result_label = ui.label().classes("text-h5 text-grey-8 mt-2")
            update_residence_time()

        with ui.link(target=router.prefix).classes("row items-center font-bold mt-4 self-center").style("text-decoration: none"):
            ui.icon("arrow_back").classes("mr-1")
            ui.label("목록으로")


@router.page("/trans_dna", dark=False)
def trans_dna() -> None:
    with theme.frame("DNA 서열 번역 (DNA Translator)"):
        with ui.card().classes("w-full max-w-lg self-center"): # Changed width
            with ui.row().classes("items-center"):
                ui.icon("translate", color="primary").classes("text-h4")
                ui.label("DNA 서열 번역").classes("text-h4")
            ui.label("DNA 서열을 6개 프레임 단백질 서열로 변환합니다. 종결코돈은 '*'로 표기됩니다.").classes("text-grey-7")
            
            result_display_html: ui.html 
            
            def on_dna_input_change(e: ValueChangeEventArguments) -> None:
                value = e.value
                if isinstance(value, str) and value.strip():
                    if is_valid_dna(value):
                        translations: Dict[str, str] = dna_translate(value) # From compute.py
                        html_output = "<div style='font-family: monospace; white-space: pre-wrap;'>"
                        for frame_key, protein_sequence in translations.items():
                            readable_frame_name = frame_key.replace("_", " ").replace("frame", " Frame ").title()
                            html_output += f"<p><b>{readable_frame_name}:</b><br/>{protein_sequence}</p>"
                        html_output += "</div>"
                        result_display_html.set_content(html_output)
                    else:
                        result_display_html.set_content('<p style="color: red;">유효하지 않은 DNA 서열입니다. (ATCG 문자만 사용)</p>')
                else:
                    result_display_html.set_content("")

            dna_input_element: UiTextarea = ui.textarea(
                label="DNA sequence",
                placeholder="DNA 서열을 여기에 입력하세요...",
                on_change=on_dna_input_change,
                validation={
                    "유효한 DNA 서열을 입력해주세요 (ATCG)": lambda val: is_valid_dna(val) if (isinstance(val, str) and val) else True,
                },
            ).classes("w-full").props("outlined")
            
            ui.label("단백질 서열 (6 Frames):").classes("text-grey-7 mt-4")
            result_display_html = ui.html("").classes("text-sm result-area border p-2 rounded")

        with ui.link(target=router.prefix).classes("row items-center font-bold mt-4 self-center").style("text-decoration: none"):
            ui.icon("arrow_back").classes("mr-1")
            ui.label("목록으로")

# Removed the unused local calculate_tm function. Biopython's Tm_NN is used.

@router.page("/tm_dna", dark=False)
def tm_dna() -> None:
    with theme.frame("DNA Tm 계산기 (DNA Tm Calculator)"):
        with ui.card().classes("w-full max-w-lg self-center"): # Changed width
            with ui.row().classes("items-center"):
                ui.icon("thermostat", color="primary").classes("text-h4") # Changed icon
                ui.label("DNA Tm 계산기").classes("text-h4")
            ui.label("DNA 서열의 Tm (녹는점) 값을 Biopython의 Tm_NN (Nearest Neighbor model)을 사용하여 계산합니다.").classes("text-grey-7")
            
            result_tm_label: Label
            
            def on_tm_dna_input_change(e: ValueChangeEventArguments) -> None:
                value = e.value
                if isinstance(value, str) and value.strip():
                    if is_valid_dna(value):
                        try:
                            dna_seq_obj = Seq(value.upper()) # Biopython Seq object
                            tm_value = MeltingTemp.Tm_NN(dna_seq_obj)
                            result_tm_label.set_text(f"{tm_value:.2f} °C")
                        except Exception as bio_exc:
                            result_tm_label.set_text(f"Tm 계산 오류: {bio_exc}")
                    else:
                        result_tm_label.set_text("유효하지 않은 DNA 서열입니다. (ATCG 문자만 사용)")
                else:
                    result_tm_label.set_text("")

            dna_input_tm: UiTextarea = ui.textarea(
                label="DNA sequence",
                placeholder="DNA 서열을 여기에 입력하세요...",
                on_change=on_tm_dna_input_change,
                validation={
                    "유효한 DNA 서열을 입력해주세요 (ATCG)": lambda val: is_valid_dna(val) if (isinstance(val, str) and val) else True,
                },
            ).classes("w-full").props("outlined")
            
            ui.label("계산된 녹는점 (Tm):").classes("text-grey-7 mt-4")
            result_tm_label = ui.label("").classes("text-h5 text-grey-8 mt-2")
            
        with ui.link(target=router.prefix).classes("row items-center font-bold mt-4 self-center").style("text-decoration: none"):
            ui.icon("arrow_back").classes("mr-1")
            ui.label("목록으로")
