import csv
import io

import plotly.graph_objects as go
import streamlit as st

REE_ELEMENTS = ["La", "Ce", "Pr", "Nd", "Sm", "Eu", "Gd", "Tb", "Dy", "Ho", "Er", "Tm", "Yb", "Lu"]


def build_sample_data():
    return [
        (
            "Beispiel A",
            {
                "La": 100,
                "Ce": 220,
                "Pr": 28,
                "Nd": 110,
                "Sm": 25,
                "Eu": 7,
                "Gd": 24,
                "Tb": 3.5,
                "Dy": 20,
                "Ho": 4.2,
                "Er": 11,
                "Tm": 1.6,
                "Yb": 10,
                "Lu": 1.5,
            },
        ),
        (
            "Beispiel B",
            {
                "La": 80,
                "Ce": 170,
                "Pr": 20,
                "Nd": 85,
                "Sm": 18,
                "Eu": 5.2,
                "Gd": 17,
                "Tb": 2.5,
                "Dy": 14,
                "Ho": 3.1,
                "Er": 8.5,
                "Tm": 1.2,
                "Yb": 7.8,
                "Lu": 1.1,
            },
        ),
    ]


def parse_uploaded_data(uploaded_file):
    text = uploaded_file.getvalue().decode("utf-8-sig")
    reader = csv.DictReader(io.StringIO(text))
    fieldnames = [name.strip() if name else "" for name in (reader.fieldnames or [])]

    if not fieldnames:
        return None

    matching_elements = [name for name in fieldnames if name in REE_ELEMENTS]
    if matching_elements:
        samples = []
        for index, row in enumerate(reader, start=1):
            sample_name = next(
                (
                    row.get(key)
                    for key in ("sample", "Sample", "name", "Name")
                    if row.get(key)
                ),
                f"Probe {index}",
            )
            values = {}
            for element in matching_elements:
                try:
                    values[element] = float(row.get(element, 0) or 0)
                except ValueError:
                    values[element] = None
            samples.append((str(sample_name), values))
        return samples

    normalized = {name.lower(): name for name in fieldnames}
    sample_key = next((normalized[key] for key in ("sample", "name") if key in normalized), None)
    element_key = next((normalized[key] for key in ("element", "ree", "elem") if key in normalized), None)
    value_key = next((normalized[key] for key in ("value", "concentration", "ppm") if key in normalized), None)

    if sample_key and element_key and value_key:
        grouped = {}
        for row in reader:
            sample_name = str(row.get(sample_key) or "Probe")
            element = str(row.get(element_key) or "").strip()
            if element not in REE_ELEMENTS:
                continue
            try:
                value = float(row.get(value_key, 0) or 0)
            except ValueError:
                continue
            grouped.setdefault(sample_name, {})[element] = value
        return [(name, values) for name, values in grouped.items()]

    return None


def build_chart(data):
    fig = go.Figure()
    for sample_name, values in data:
        ordered_values = [(element, values.get(element)) for element in REE_ELEMENTS if values.get(element) is not None]
        if not ordered_values:
            continue
        x_values = [element for element, _ in ordered_values]
        y_values = [value for _, value in ordered_values]
        fig.add_trace(
            go.Scatter(
                x=x_values,
                y=y_values,
                mode="lines+markers",
                name=sample_name,
                hovertemplate="<b>%{x}</b><br>Wert: %{y}<extra></extra>",
            )
        )

    fig.update_layout(
        title="Interaktives REE-Diagramm",
        xaxis_title="Elemente (La bis Lu)",
        yaxis_title="Konzentration",
        template="plotly_white",
        hovermode="x unified",
        legend_title="Probe",
    )
    fig.update_xaxes(type="category")
    return fig


st.set_page_config(page_title="REE-Diagramm", layout="wide")
st.title("🌍 Geochemisches REE-Diagramm")
st.write(
    "Lade eine CSV-Datei mit Seltenen Erden hoch. Die X-Achse zeigt La bis Lu und die Y-Achse die Werte der einzelnen Elemente."
)

uploaded_file = st.file_uploader("CSV-Datei hochladen", type=["csv"])

if uploaded_file is not None:
    data = parse_uploaded_data(uploaded_file)
    if data is None:
        st.error("Die Datei konnte nicht gelesen werden. Bitte nutze Spalten wie La, Ce, Pr, …, Lu oder ein Long-Format mit sample/element/value.")
        data = build_sample_data()
    else:
        st.success(f"Datei geladen: {uploaded_file.name}")
else:
    st.info("Keine Datei hochgeladen. Ein Beispiel-Diagramm wird angezeigt.")
    data = build_sample_data()

fig = build_chart(data)
st.plotly_chart(fig, use_container_width=True)




