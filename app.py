import pandas as pd
import streamlit as st
import pydeck as pdk

st.title("NYC Sanitation Fines Explorer")

df = pd.read_csv("data/escalated_tickets_1_to_3_units_corrected.csv")

st.write(
    "Explore escalated sanitation violations with outstanding balances "
    "on 1–3 unit residential properties in ZIP codes 10469 and 11207, "
    "two areas where a review of NYC sanitation enforcement records "
    "found significant outstanding fines."
)

zip_codes = ["Both ZIP codes", "10469", "11207"]

selected_zip = st.selectbox("Choose a ZIP code", zip_codes)

if selected_zip != "Both ZIP codes":
    df = df[df["Violation Location (Zip Code)"].astype(str) == selected_zip]


property_data = df.groupby("BBL").agg(
    address=("address", "first"),
    zip_code=("Violation Location (Zip Code)", "first"),
    latitude=("latitude", "first"),
    longitude=("longitude", "first"),
    tickets=("Ticket Number", "count"),
    balance=("Balance Due", "sum")
).reset_index()

col1, col2, col3 = st.columns(3)

col1.metric("Properties", len(property_data))
col2.metric("Tickets", df["Ticket Number"].nunique())
col3.metric("Total balance recorded", f"${df['Balance Due'].sum():,.0f}")

st.markdown("""
A review of five years of sanitation enforcement records identified
particularly high levels of outstanding ticket debt in two ZIP codes.

In the Bronx's 10469 ZIP code, covering East Bronx, Pelham Gardens
and Baychester, more than 5,300 tickets carried approximately
$1.6 million in outstanding balances.

In Brooklyn's 11207 ZIP code, covering New Lots, East New York
and Starrett City, nearly 4,700 tickets carried approximately
$1.4 million in outstanding balances.

The map below focuses on escalated tickets with outstanding balances
at 1–3 unit residential properties in these two ZIP codes.
""")

property_data = property_data.dropna(
    subset=["latitude", "longitude"]
)

layer = pdk.Layer(
    "ScatterplotLayer",
    data=property_data,
    get_position="[longitude, latitude]",
    get_radius=50,
    get_fill_color=[200, 50, 50, 180],
    pickable=True
)

# Set map position based on selected ZIP code
if selected_zip == "Both ZIP codes":
    latitude = (
        property_data["latitude"].min() +
        property_data["latitude"].max()
    ) / 2

    longitude = (
        property_data["longitude"].min() +
        property_data["longitude"].max()
    ) / 2

    zoom = 10

else:
    latitude = property_data["latitude"].mean()
    longitude = property_data["longitude"].mean()
    zoom = 12

view = pdk.ViewState(
    latitude=latitude,
    longitude=longitude,
    zoom=zoom,
    pitch=0
)

deck = pdk.Deck(
    layers=[layer],
    initial_view_state=view,
    tooltip={
        "text": "Address: {address}\nZIP: {zip_code}\nTickets: {tickets}\nBalance: ${balance}"
    }
)

st.pydeck_chart(deck)

st.caption(
    "Each dot represents one property, grouped by its BBL. "
    "A property may have multiple tickets. The figures above reflect "
    "the records included in this dataset, not the total number of "
    "violations or outstanding debt in either ZIP code."
)

st.caption(
    "The dataset covers violations issued between October 14, 2021 "
    "and July 10, 2026."
)

st.subheader("Look up a property")

selected_address = st.selectbox(
    "Choose an address",
    property_data["address"].dropna().unique()
)

property_tickets = df[df["address"] == selected_address]

st.write("Violation history for:", selected_address)

st.dataframe(
    property_tickets[
        ["Ticket Number", "Violation Date",
         "Charge #1: Code Description",
         "Hearing Status", "Balance Due"]
    ]
)


st.subheader("Search sanitation violations by address")

search_address = st.text_input(
    "Enter a street address",
    placeholder="e.g. 527 New Jersey Avenue"
)

if search_address:
    matching_properties = property_data[
        property_data["address"].astype(str).str.contains(
            search_address, case=False, na=False
        )
    ]

    if not matching_properties.empty:
        st.write("Matching properties:")

        selected_address = st.selectbox(
            "Select a property",
            matching_properties["address"].unique()
        )

        property_tickets = df[
            df["address"] == selected_address
        ]

        st.write("Violation history:", selected_address)

        st.dataframe(
            property_tickets[
                ["Ticket Number", "Violation Date",
                 "Charge #1: Code Description",
                 "Hearing Status", "Balance Due"]
            ],
            use_container_width=True
        )

    else:
        st.warning("No matching properties found. Try another address.")

st.subheader("About the data")

st.write(
    "This dataset combines records from the NYC Department of "
    "Sanitation's [DSNY Sanitation OATH Database]"
    "(https://data.cityofnewyork.us/City-Government/DSNY-Sanitation-Oath-Database/r78k-82m3/about_data) "
    "with property information from the NYC Department of City Planning's "
    "[PLUTO database]"
    "(https://data.cityofnewyork.us/City-Government/Primary-Land-Use-Tax-Lot-Output-PLUTO-/64uk-42ks/about_data). "
    "The two datasets were merged using Borough-Block-Lot (BBL) identifiers "
    "to connect sanitation enforcement records with property addresses, "
    "building characteristics, and geographic coordinates. The data was "
    "then filtered to include 1–3 unit residential properties in ZIP codes "
    "10469 and 11207, with escalated violations and outstanding balances. "
    "The resulting dataset contains 10,096 ticket records across 2,423 properties."
)
