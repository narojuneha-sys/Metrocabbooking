import streamlit as st
st.title("METRO + CAB Booking")
#metro station list
stations =[
    "JNTUH",
    "MYP",
    "AMEERPET",
    "lBNAGAR"
]
from_station=st.selectbox("fromStation",stations)
to_station=st.selectbox("tostation",stations)
tickets=st.number_input("Number of tickets",min_value=1,value=1)
need_cab=st.radio("do you need a cab?",
                  ["yes","No"],index=None)
cab_destination = ""
cab_fare=0
if need_cab=="yes":
    cab_destination=st.text_input("enter your cab destination")
    cab_fare=130
if st.button("Book"):
    if from_station == to_station:
        st.error("from and to stations cannot be same! ")
    else:
        metro_fare=30 * tickets
        total=metro_fare+cab_fare
        st.success("Booking done!")     
        st.subheader("***bill Details********")     
        st.write(f"from station :{from_station}")     
        st.write(f"to station :{to_station}")     
        st.write(f"Tickets :{tickets}")
        st.write(f"Metro :{metro_fare}")
        if need_cab=="yes":
            st.write(f"cab from:{to_station}")
            st.write(f"to:{cab_destination}")
            st.write(f" cab bill:{cab_fare}")
            st.write(f"---Total---{total}")
        

