"""
tips_dashboard.py
An interactive Dash application that displays the distribution of restaurant
bills from the Plotly 'tips' dataset, filtered by day of the week.

Run with:  python tips_dashboard.py
Then open: http://127.0.0.1:8050
"""

# ---------------------------------------------------------------------------
# 1. IMPORTS
# ---------------------------------------------------------------------------
import pandas as pd                      # dataframe handling / filtering
import plotly.express as px              # builds the violin figure object
from dash import Dash, dcc, html, Input, Output   # the web framework itself

# ---------------------------------------------------------------------------
# 2. DATA
# ---------------------------------------------------------------------------
# px.data.tips() ships with plotly, so there is no CSV to download.
# Columns: total_bill, tip, sex, smoker, day, time, size   (244 rows)
df = px.data.tips()

# The four values that will populate the dropdown: Thur, Fri, Sat, Sun.
# Sorting by the order they appear keeps the weekday sequence natural.
DAYS = list(df["day"].unique())

# ---------------------------------------------------------------------------
# 3. APP + LAYOUT
# ---------------------------------------------------------------------------
app = Dash(__name__)
app.title = "Tips Dashboard"

app.layout = html.Div(
    style={"fontFamily": "Arial, Helvetica, sans-serif",
           "maxWidth": "900px",
           "margin": "40px auto"},
    children=[

        # --- Title -------------------------------------------------------
        html.H1(
            "Restaurant Bill Distribution by Day",
            style={"textAlign": "center"},
        ),

        html.P(
            "Select a day of the week to see the distribution of total bills.",
            style={"textAlign": "center", "color": "#555"},
        ),

        # --- Input: the dropdown ----------------------------------------
        # The id is the handle the callback uses to listen to this component.
        dcc.Dropdown(
            id="day-dropdown",
            options=[{"label": d, "value": d} for d in DAYS],
            value=DAYS[0],        # default selection so the app isn't blank
            clearable=False,      # prevents a None value reaching the callback
            style={"width": "300px", "margin": "0 auto 30px auto"},
        ),

        # --- Output: the chart -------------------------------------------
        # Empty on page load. The callback fills its `figure` property.
        dcc.Graph(id="violin-chart"),

        # --- Optional second output: quick stats for the analysis questions
        html.Div(
            id="stats-panel",
            style={"textAlign": "center", "fontSize": "16px", "color": "#333"},
        ),
    ],
)


# ---------------------------------------------------------------------------
# 4. CALLBACK
# ---------------------------------------------------------------------------
@app.callback(
    Output("violin-chart", "figure"),   # what gets written to
    Output("stats-panel", "children"),  # second output (delete if not needed)
    Input("day-dropdown", "value"),     # what gets watched
)
def update_violin(selected_day):
    """Filter the dataframe to one day and rebuild the violin plot."""

    # selected_day arrives as a string, e.g. "Sat"
    dff = df[df["day"] == selected_day]

    fig = px.violin(
        dff,
        y="total_bill",         # the numeric variable whose shape we're showing
        x="sex",                # one violin per group; remove for a single violin
        color="sex",            # visually separates the two groups
        box=True,               # draws the quartile box inside the violin
        points="all",           # shows every individual bill as a dot
        hover_data=["tip", "size"],
        title=f"Total Bill Distribution — {selected_day}",
    )
    fig.update_layout(
        yaxis_title="Total Bill ($)",
        xaxis_title="",
        transition_duration=300,   # smooths the redraw between selections
    )

    stats = (
        f"{selected_day}: {len(dff)} bills | "
        f"median ${dff['total_bill'].median():.2f} | "
        f"mean ${dff['total_bill'].mean():.2f} | "
        f"max ${dff['total_bill'].max():.2f} | "
        f"mean tip ${dff['tip'].mean():.2f}"
    )

    # Returned in the same order as the Outputs above.
    return fig, stats


# ---------------------------------------------------------------------------
# 5. RUN
# ---------------------------------------------------------------------------
if __name__ == "__main__":
    app.run(debug=True)
