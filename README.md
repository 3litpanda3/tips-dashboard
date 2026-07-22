# Tips Dashboard

An interactive Plotly Dash application that visualizes the distribution of
restaurant bills from the `tips` dataset, filtered by day of the week.

Built for DATA6903, Applied Data Science.

## What it does

A dropdown lets you select one of four days (Thursday through Sunday). The
violin chart below updates to show the distribution of total bills for the
selected day, split by customer sex, with a boxplot overlay and every
individual observation plotted alongside it. A text summary underneath reports
the count, median, mean, maximum bill, and mean tip for the selection.

## Dataset

The `tips` dataset ships with Plotly (`px.data.tips()`), so there is no file to
download. It contains 244 rows and 7 columns. Each row is a single check
recorded by one server at one restaurant over roughly two and a half months:
total bill, tip, customer sex, smoker status, day, meal time, and party size.

Because every observation comes from a single establishment, any pattern the
dashboard surfaces describes that restaurant rather than restaurants generally.

## Running locally

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install dash plotly
python tips_dashboard.py
```

Then open http://127.0.0.1:8050 in a browser. Stop the server with `Ctrl+C`.

## How it works

The app has three parts:

**Layout** describes the page as a tree of Python objects. It is entirely
static, and defines only what exists, not what happens.

**The callback** provides interactivity. `Input("day-dropdown", "value")`
watches the dropdown's selected value. `Output("violin-chart", "figure")`
receives whatever the function returns. When the value changes, Dash calls the
function with the new day, which filters the dataframe and builds a fresh
figure.

**Component ids** are the only link between the two. The dropdown and the graph
never reference each other directly. They are connected solely because their
ids appear as the Input and Output of the same callback.

## Requirements

- Python 3.9+
- dash
- plotly
