# TODO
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
    translate,
)
from typing import Tuple

# tailwind style
title = Tailwind().font_weight("extrabold").text_color("blue-600")
desc = Tailwind().font_weight("normal").text_color("gray-600").font_size("base")
input = Tailwind().font_weight("bold").text_color("gray-600").font_size("normal")
output = Tailwind().font_weight("bold").font_size("lg")


# validator fuction
def is_valid_dna(sequence: str) -> bool:
    seq = sequence.upper()
    return len(seq) == (
        seq.count("T") + seq.count("C") + seq.count("A") + seq.count("G")
    )


def is_valid_protein(sequence: str) -> Tuple[bool, str]:
    # 아미노산 코드와 검증에 사용할 문자열을 정의합니다.
    amino_acids = "ACDEFGHIKLMNPQRSTVWY"
    sequence = sequence.upper()  # 대소문자를 구분하지 않도록 대문자로 변환

    # 입력된 서열이 아미노산 코드로만 이루어져 있는지 확인합니다.
    for aa in sequence:
        if aa not in amino_acids:
            return False, f"'{aa}'는 올바른 아미노산 코드가 아닙니다."

    # 모든 확인 사항을 통과하면 유효한 서열로 간주
    return True, "유효한 단백질 서열입니다."


# Index view
router = APIRouter(prefix="/toolbox")


@router.page("/")
def example_page() -> None:
    with theme.frame("Toolbox"):
        ui.image("/static/logo_biohacker.png").classes("h-48 w-48")
        with ui.expansion("Toolbox", icon="work").classes("w-96"):
            with ui.grid(columns=2):
                ui.link("더하기", "/toolbox/sum").tailwind(input)
                ui.link("곱하기", "/toolbox/multi").tailwind(input)
                ui.link("버퍼 계산기", "/toolbox/cal_buffer").tailwind(input)
                ui.link("버퍼 희석 계산기", "/toolbox/cal_buffer_dilute").tailwind(
                    input
                )
                ui.link("선형 유속 계산기", "/toolbox/cal_linearflow").tailwind(input)
                ui.link("부피 유속 계산기", "/toolbox/cal_flowrate").tailwind(input)
                ui.link("Residence time 계산기", "/toolbox/cal_residence").tailwind(
                    input
                )
                ui.link("단백질 농도 계산기", "/toolbox/cal_protein_mol").tailwind(
                    input
                )
                ui.link("단백질 변환", "/toolbox/trans_dna").tailwind(input)


# Detaill view
@router.page("/sum", dark=False)
def cal_sum() -> None:
    with theme.frame("더하기"):
        with ui.card().classes("w-96"):
            with ui.row():
                ui.icon("calculate", color="").classes("text-h4")
                ui.label("더하기 계산기").classes("text-h4")
            ui.label("숫자 더하기").classes("text-grey-7")
            result = ui.label("결과: ").classes("text-h5 text-grey-8")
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
        with (
            ui.link(target=router.prefix)
            .classes("row items-center font-bold")
            .style("text-decoration: none")
        ):
            ui.icon("arrow_back").classes("")
            ui.label("목록으로")


@router.page("/multi", dark=False)
def cal_multi() -> None:
    with theme.frame("곱하기 계산기"):
        with ui.card().classes("w-96"):
            with ui.row():
                ui.icon("calculate", color="").classes("text-h4")
                ui.label("곱하기 계산기").classes("text-h4")
            ui.label("숫자 2개 곱하기").classes("text-grey-7")
            result = ui.label("결과: ").classes("text-h5 text-grey-8")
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
        with (
            ui.link(target=router.prefix)
            .classes("row items-center font-bold")
            .style("text-decoration: none")
        ):
            ui.icon("arrow_back").classes("")
            ui.label("목록으로")


@router.page("/cal_buffer", dark=False)
def cal_buffer() -> None:
    with theme.frame("Buffer calculator"):
        with ui.card().classes("w-96"):
            with ui.row():
                ui.icon("calculate", color="").classes("text-h4")
                ui.label("버퍼 계산기").classes("text-h4")
            ui.label("원하는 농도의 용액을 만들기 위한 시약 양(g)").classes(
                "text-grey-7"
            )
            ui.markdown(
                """
                        **Molar solution equation:**

                        desired molarity×formula weight×solution final volume(L)=grams needed
                        """
            )
            result = ui.label("필요한 시약(g): ").classes("text-h5 text-grey-8")
            volume = ui.number(
                label="원하는 부피(L)",
                value=1.0,
                format="%.2f",
                on_change=lambda e: result.set_text(
                    f"{mw.value * molar.value / e.value} g"
                ),
                validation={"Input needs to bigger than 0": lambda value: value > 0},
            )
            molar = ui.number(
                label="원하는 농도(M)",
                value=1.0,
                format="%.2f",
                on_change=lambda e: result.set_text(
                    f"{e.value * mw.value / volume.value} g"
                ),
                validation={"Input needs to bigger than 0": lambda value: value > 0},
            )
            mw = ui.number(
                label="시약의 분자량(g/mol)",
                value=1.0,
                format="%.2f",
                on_change=lambda e: result.set_text(
                    f"{e.value * molar.value / volume.value} g"
                ),
                validation={"Input needs to bigger than 0": lambda value: value > 0},
            )
        with (
            ui.link(target=router.prefix)
            .classes("row items-center font-bold")
            .style("text-decoration: none")
        ):
            ui.icon("arrow_back").classes("")
            ui.label("목록으로")


@router.page("/cal_buffer_dilute", dark=False)
def cal_buffer_dilute() -> None:
    with theme.frame(""):
        with ui.card().classes("w-96"):
            with ui.row():
                ui.icon("calculate", color="").classes("text-h4")
                ui.label("버퍼 희석 계산기").classes("text-h4")
            ui.label("Stock 버퍼의 넣어줄 양(L)을 계산하기").classes("text-grey-7")
            ui.markdown(
                """
                        **Equation:**

                        desired molarity(M)×solution final volume(L)/stock buffermolarity(M)=stock solution volume(L) needed
                        """
            )
            result = ui.label("필요한 Stock 버퍼의 양(L): ").classes(
                "text-h5 text-grey-8"
            )
            volume1 = ui.number(
                label="원하는 부피(L)",
                value=1.0,
                format="%.2f",
                on_change=lambda e: result.set_text(
                    f"{e.value * molar1.value / molar2.value} L"
                ),
                validation={"Input needs to bigger than 0": lambda value: value > 0},
            )
            molar1 = ui.number(
                label="원하는 농도(M)",
                value=1.0,
                format="%.2f",
                on_change=lambda e: result.set_text(
                    f"{e.value * volume1.value / molar2.value} L"
                ),
                validation={"Input needs to bigger than 0": lambda value: value > 0},
            )
            molar2 = ui.number(
                label="시약의 분자량(g/mol)",
                value=1.0,
                format="%.2f",
                on_change=lambda e: result.set_text(
                    f"{volume1.value * molar1.value / e.value} L"
                ),
                validation={"Input needs to bigger than 0": lambda value: value > 0},
            )
        with (
            ui.link(target=router.prefix)
            .classes("row items-center font-bold")
            .style("text-decoration: none")
        ):
            ui.icon("arrow_back").classes("")
            ui.label("목록으로")


@router.page("/cal_protein_mol", dark=False)
def cal_protein_mol() -> None:
    with theme.frame(""):
        with ui.card().classes("w-96"):
            with ui.row():
                ui.icon("calculate", color="").classes("text-h4")
                ui.label("단백질 몰농도 계산기").classes("text-h4")
            ui.label("단백질 농도를 몰 농도로 변환하기").classes("text-grey-7")
            ui.markdown(
                """
                        **Equation:**

                        Molarity (M) = (Mass (g) / Molecular Weight (g/mol)) * 1000
                        """
            )
            result = ui.label("단백질의 농도(mM): ").classes("text-h5 text-grey-8")
            conc = ui.number(
                label="단백질의 농도(mg/ml)",
                value=1.0,
                format="%.2f",
                on_change=lambda e: result.set_text(
                    f"{e.value / 1000 / (mw.value * 1000) * 1000} mM"
                ),
                validation={"Input needs to bigger than 0": lambda value: value > 0},
            )
            mw = ui.number(
                label="단백질의 분자량(kDa)",
                value=150,
                on_change=lambda e: result.set_text(
                    f"{conc.value / 1000 / (e.value * 1000) * 1000} mM"
                ),
                validation={"Input needs to bigger than 0": lambda value: value > 0},
            )
        with (
            ui.link(target=router.prefix)
            .classes("row items-center font-bold")
            .style("text-decoration: none")
        ):
            ui.icon("arrow_back").classes("")
            ui.label("목록으로")


@router.page("/cal_linearflow", dark=False)
def cal_linearflow() -> None:
    with theme.frame(""):
        with ui.card().classes("w-96"):
            with ui.row():
                ui.icon("calculate", color="").classes("text-h4")
                ui.label("선형 유속(linear flow) 계산기").classes("text-h4")
            ui.label("컬럼에 지나가는 용매의 속도를 계산하기").classes("text-grey-7")
            ui.markdown(
                """
                        **Equation:**

                        Volumetric flow rate (L/h) = (flow velocity (cm/h) * (column crossectional area (cm2) /1000).

                        ##### From mL/min to using a syringe
                        - 1 mL/min = approximately 30 drops/min on a HiTrap 1 mL column
                        - 5 mL/min = approximately 120 drops/min on a HiTrap 5 mL column
                        """
            )
            result = ui.label("선형 유속(cm/h): ").classes("text-h5 text-grey-8")
            flowrate = ui.number(
                label="부피 유속(ml/min)",
                value=1.0,
                format="%.2f",
                on_change=lambda e: result.set_text(
                    f"{(e.value * 60) / (math.pi * ((diameter.value / 2) ** 2))} cm/h"
                ),
                validation={"Input needs to bigger than 0": lambda value: value > 0},
            )
            diameter = ui.number(
                label="컬럼의 지름(cm)",
                value=1,
                on_change=lambda e: result.set_text(
                    f"{(flowrate.value * 60) / (math.pi * ((e.value / 2) ** 2))} cm/h"
                ),
                validation={"Input needs to bigger than 0": lambda value: value > 0},
            )
        with (
            ui.link(target=router.prefix)
            .classes("row items-center font-bold")
            .style("text-decoration: none")
        ):
            ui.icon("arrow_back").classes("")
            ui.label("목록으로")


@router.page("/cal_flowrate", dark=False)
def cal_flowrate() -> None:
    with theme.frame(""):
        with ui.card().classes("w-96"):
            with ui.row():
                ui.icon("calculate", color="").classes("text-h4")
                ui.label("유속(flowrate) 계산기").classes("text-h4")
            ui.label("컬럼에 지나가는 용매의 속도를 계산하기").classes("text-grey-7")
            ui.markdown(
                """
                        **Equation:**

                        Volumetric flow rate (L/h) = (flow velocity (cm/h) * (column crossectional area (cm2) /1000).

                        ##### From mL/min to using a syringe
                        - 1 mL/min = approximately 30 drops/min on a HiTrap 1 mL column
                        - 5 mL/min = approximately 120 drops/min on a HiTrap 5 mL column
                        """
            )
            result = ui.label("부피 유속(ml/min): ").classes("text-h5 text-grey-8")
            linearflow = ui.number(
                label="선형 유속(cm/h)",
                value=305,
                on_change=lambda e: result.set_text(
                    f"{e.value * (math.pi * (diameter.value / 2) ** 2) / 60} ml/min"
                ),
                validation={"Input needs to bigger than 0": lambda value: value > 0},
            )
            diameter = ui.number(
                label="컬럼의 지름(cm)",
                value=1,
                on_change=lambda e: result.set_text(
                    f"{linearflow.value * (math.pi * (e.value / 2) ** 2) / 60} ml/min"
                ),
                validation={"Input needs to bigger than 0": lambda value: value > 0},
            )
        with (
            ui.link(target=router.prefix)
            .classes("row items-center font-bold")
            .style("text-decoration: none")
        ):
            ui.icon("arrow_back").classes("")
            ui.label("목록으로")


@router.page("/cal_residence", dark=False)
def cal_residence() -> None:
    with theme.frame(""):
        with ui.card().classes("w-96"):
            with ui.row():
                ui.icon("calculate", color="").classes("text-h4")
                ui.label("Residence time 계산기").classes("text-h4")
            ui.label("컬럼에 용매가 머무르는 시간을 계산하기").classes("text-grey-7")
            # ui.markdown("""
            #             **Equation:**

            #             Volumetric flow rate (L/h) = (flow velocity (cm/h) * (column crossectional area (cm2) /1000).
            #             """)
            result = ui.label("Residence time(min): ").classes("text-h5 text-grey-8")
            flowrate = ui.number(
                label="선형 유속(cm/h)",
                value=305.0,
                format="%.2f",
                on_change=lambda e: result.set_text(
                    f"{bed_height.value / e.value * 60} min"
                ),
                validation={"Input needs to bigger than 0": lambda value: value > 0},
            )
            bed_height = ui.number(
                label="컬럼의 길이(cm)",
                value=10,
                on_change=lambda e: result.set_text(
                    f"{e.value / flowrate.value * 60} min"
                ),
                validation={"Input needs to bigger than 0": lambda value: value > 0},
            )
        with (
            ui.link(target=router.prefix)
            .classes("row items-center font-bold")
            .style("text-decoration: none")
        ):
            ui.icon("arrow_back").classes("")
            ui.label("목록으로")


@router.page("/trans_dna", dark=False)
def trans_dna() -> None:
    with theme.frame("DNA translator"):
        with ui.card().classes("w-96"):
            with ui.row():
                ui.icon("calculate", color="").classes("text-h4")
                ui.label("DNA 서열 번역").classes("text-h4")
            ui.label(
                "DNA 서열을 단백질 서열로 변환하기, 종결코돈은 '*'로 표기"
            ).classes("text-grey-7")
            ui.textarea(
                label="DNA sequence",
                placeholder="start typing",
                on_change=lambda e: result.set_text(translate(e.value.upper())),
                validation={
                    "Input needs to DNA sequence": lambda value: is_valid_dna(value)
                },
            ).classes("w-80")
            ui.label("단백질 서열:").classes("text-grey-7")
            result = ui.label("").classes("text-sm")
        with (
            ui.link(target=router.prefix)
            .classes("row items -center font-bold")
            .style("text-decoration: none")
        ):
            ui.icon("arrow_back").classes("")
            ui.label("목록으로")


def calculate_tm(dna_sequence: str) -> float:
    """
    Calculate the melting temperature (Tm) of a DNA sequence.

    Parameters:
    - dna_sequence (str): The input DNA sequence (e.g., "ATGCATGC").

    Returns:
    - tm (float): The melting temperature in degrees Celsius (°C).
    """

    # Count the number of GC and AT base pairs
    gc_count = dna_sequence.count("GC")
    at_count = dna_sequence.count("AT")

    # Calculate the Tm using the nearest-neighbor model
    tm = (gc_count * 4) + (at_count * 2)

    return tm


from Bio.SeqUtils import MeltingTemp


@router.page("/tm_dna", dark=False)
def tm_dna() -> None:
    with theme.frame("DNA Tm calculator"):
        with ui.card().classes("w-96"):
            with ui.row():
                ui.icon("calculate", color="").classes("text-h4")
                ui.label("DNA 서열의 Tm(녹는 점) 값 계산").classes("text-h4")
            ui.label(
                "간단한 Tm 값을 계산하는 방법으로 서열 내의 GC 및 AT 쌍의 수를 고려하여 Tm 값을 계산합니다."
            ).classes("text-grey-7")
            ui.textarea(
                label="DNA sequence",
                placeholder="start typing",
                on_change=lambda e: result.set_text(MeltingTemp.Tm_NN(e.value.upper())),
                validation={
                    "Input needs to DNA sequence": lambda value: is_valid_dna(value)
                },
            ).classes("w-80")
            ui.label("The melting temperature(°C):").classes("text-grey-7")
            result = ui.label("").classes("text-sm")
        with (
            ui.link(target=router.prefix)
            .classes("row items-center font-bold")
            .style("text-decoration: none")
        ):
            ui.icon("arrow_back").classes("")
            ui.label("목록으로")
