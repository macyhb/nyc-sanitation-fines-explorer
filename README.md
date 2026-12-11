# NYC Sanitation Fines Explorer

An interactive data application exploring escalated NYC sanitation violations and outstanding fines on small residential properties.

[View the Live Interactive Dashboard](https://nyc-sanitation-fines-explorer.streamlit.app/)

## About the Project

This project examines sanitation enforcement on 1–3 unit residential properties in two New York City ZIP codes, 10469 and 11207.

The application allows users to explore properties with escalated sanitation violations and outstanding balances, examine geographic patterns, and look up individual properties to review their violation histories.

## Explore the Application

The Streamlit application includes:

- **Interactive map:** Each point represents a property, with violation records grouped by BBL.
- **ZIP code filter:** Explore both ZIP codes or select one individually.
- **Summary statistics:** View the number of properties, tickets, and total outstanding balance.
- **Property search:** Search by street address and examine a property's violation history.
- **Map tooltips:** View property addresses, ZIP codes, ticket counts, and outstanding balances.

## Data Sources

This project combines two publicly available datasets from NYC Open Data:

- [DSNY Sanitation OATH Database](https://data.cityofnewyork.us/City-Government/DSNY-Sanitation-OATH-Database/r78k-82m3)
- [Primary Land Use Tax Lot Output (PLUTO)](https://data.cityofnewyork.us/City-Government/Primary-Land-Use-Tax-Lot-Output-PLUTO-/64uk-42ks)

The datasets were joined using Borough-Block-Lot (BBL) identifiers to connect sanitation enforcement records with property information and geographic coordinates.

The resulting dataset was filtered to include 1–3 unit residential properties in ZIP codes 10469 and 11207 with escalated violations and outstanding balances.

## Key Figures

- **10,096** sanitation ticket records
- **2,423** unique properties
- **$2,948,452** in recorded outstanding balances

These figures reflect the filtered dataset used in the application.

## Methods and Tools

- Python
- Pandas for data cleaning, filtering, and aggregation
- Streamlit for the interactive web application
- PyDeck for geospatial visualization
- BBL identifiers for joining property and enforcement records

## Running the Application

Install the required packages:

```bash
pip install -r requirements.txt
```

Run the application:

```bash
streamlit run app.py
```
