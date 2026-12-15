
import pandas as pd
import plotly.express as px


def create_chart(dataframe: pd.DataFrame):
    """Choose and create a suitable chart for query results."""

    # No data means there is nothing to visualise.
    if dataframe.empty:
        return None

    # Identify numeric and non-numeric columns.
    numeric_columns = dataframe.select_dtypes(
        include="number"
    ).columns.tolist()

    categorical_columns = dataframe.select_dtypes(
        exclude="number"
    ).columns.tolist()

    # Case 1: Category + numeric value -> Bar chart.
    if categorical_columns and numeric_columns:
        x_column = categorical_columns[0]
        y_column = numeric_columns[0]

        figure = px.bar(
            dataframe,
            x=x_column,
            y=y_column,
            title=f"{y_column} by {x_column}",
            template="plotly_white",
        )

    # Case 2: Two numeric columns -> Scatter plot.
    elif len(numeric_columns) >= 2:
        figure = px.scatter(
            dataframe,
            x=numeric_columns[0],
            y=numeric_columns[1],
            title=f"{numeric_columns[1]} vs {numeric_columns[0]}",
            template="plotly_white",
        )

    # Case 3: One numeric column -> Histogram.
    elif len(numeric_columns) == 1:
        column = numeric_columns[0]

        figure = px.histogram(
            dataframe,
            x=column,
            title=f"Distribution of {column}",
            template="plotly_white",
        )

    # No suitable numeric data.
    else:
        return None

    # Improve chart appearance.
    figure.update_layout(
        height=400,
        margin={"l": 20, "r": 20, "t": 60, "b": 20},
        xaxis_title=None,
        yaxis_title=None,
    )

    return figure
