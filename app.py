"""Streamlit interface for the algebra and geometry formulas."""

import math

import streamlit as st

from basic_algebra_geometry import (
    area_of_rectangle,
    area_of_triangle,
    calculate_slope,
    linear_function,
    perimeter_of_rectangle,
    percentage_increase,
    pythagorean_hypotenuse,
    simple_interest,
    solve_linear_equation,
    volume_of_cylinder,
)


FORMULAS = {
    "Solve a linear equation": {
        "expression": r"ax + b = 0 \quad\Rightarrow\quad x = -\frac{b}{a}",
        "inputs": (("a", 2.0), ("b", 10.0)),
        "function": solve_linear_equation,
        "result": "x",
    },
    "Calculate slope": {
        "expression": r"m = \frac{\text{change in } y}{\text{change in } x}",
        "inputs": (("Change in y", 8.0), ("Change in x", 2.0)),
        "function": calculate_slope,
        "result": "Slope",
    },
    "Evaluate a linear function": {
        "expression": r"y = mx + 5",
        "inputs": (("Slope (m)", 3.0), ("x", 4.0)),
        "function": linear_function,
        "result": "y",
    },
    "Percentage increase": {
        "expression": r"\frac{\text{new} - \text{original}}{\text{original}} \times 100",
        "inputs": (("Original value", 50.0), ("New value", 75.0)),
        "function": percentage_increase,
        "result": "Percentage increase",
    },
    "Simple interest": {
        "expression": r"\text{Interest} = \text{principal} \times \frac{\text{rate}}{100} \times \text{time}",
        "inputs": (("Principal", 1000.0), ("Annual rate (%)", 5.0)),
        "function": simple_interest,
        "result": "Interest",
    },
    "Area of a rectangle": {
        "expression": r"A = \text{length} \times \text{width}",
        "inputs": (("Length", 5.0), ("Width", 10.0)),
        "function": area_of_rectangle,
        "result": "Area",
    },
    "Area of a triangle": {
        "expression": r"A = \frac{1}{2} \times \text{base} \times \text{height}",
        "inputs": (("Base", 6.0), ("Height", 4.0)),
        "function": area_of_triangle,
        "result": "Area",
    },
    "Pythagorean theorem": {
        "expression": r"c = \sqrt{a^2 + b^2}",
        "inputs": (("Leg a", 3.0), ("Leg b", 4.0)),
        "function": pythagorean_hypotenuse,
        "result": "Hypotenuse",
    },
    "Perimeter of a rectangle": {
        "expression": r"P = 2 \times (\text{length} + \text{width})",
        "inputs": (("Length", 5.0), ("Width", 10.0)),
        "function": perimeter_of_rectangle,
        "result": "Perimeter",
    },
    "Volume of a cylinder": {
        "expression": r"V = \pi r^2 h",
        "inputs": (("Radius", 3.0), ("Height", 5.0)),
        "function": volume_of_cylinder,
        "result": "Volume",
    },
}

st.set_page_config(page_title="Algebra & Geometry Calculator", page_icon="📐")
st.title("Algebra & Geometry Calculator")
st.write("Choose a formula, enter its values, and calculate the result.")

formula_name = st.selectbox("Choose a formula", tuple(FORMULAS))
formula = FORMULAS[formula_name]
st.latex(formula["expression"])

with st.form("formula_inputs"):
    columns = st.columns(2)
    values = [
        columns[index].number_input(
            label,
            value=default,
            step=1.0,
            key=f"{formula_name}_{index}",
        )
        for index, (label, default) in enumerate(formula["inputs"])
    ]
    calculate = st.form_submit_button("Calculate")

if calculate:
    try:
        result = formula["function"](*values)
        if not math.isfinite(result):
            st.error("The result is too large to represent. Try smaller values.")
        else:
            suffix = "%" if formula_name == "Percentage increase" else ""
            st.success(f"{formula['result']}: {result:,.10g}{suffix}")
    except ValueError as error:
        st.error(str(error))
