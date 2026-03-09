import streamlit as st
import pandas as pd

from db_connection import get_connection

conn=get_connection()
conn.autocommit=True
cur=conn.cursor()

def crud_page():

    st.header('CRUD OPERATION')
    # st.subheader(f'Create , Read , Update, Delete')
    options=['View player','Insert player','Update player','Delete Player']
    selection=st.selectbox('Choose Options',options,index=None)

    if selection=='View player':
        st.subheader("📋 Players Data")
        query='select * from stats'
        df=pd.read_sql(query,conn)
        st.dataframe(df)
    elif selection=='Insert player':
        st.subheader("➕ Add Player")
        with st.form("player_form"):
            
            col1, col2 = st.columns(2)

            with col1:
                player_id = st.number_input("Player ID", min_value=1, step=1)
                matches = st.number_input("Matches", min_value=0, step=1)
                runs = st.number_input("Runs", min_value=0, step=1)

            with col2:
                name = st.text_input("Player Name")
                innings = st.number_input("Innings", min_value=0, step=1)
                avg = st.text_input("Average")

            submitted = st.form_submit_button("Submit")

        if submitted:
            try:
                query='insert into stats values(%s,%s,%s,%s,%s,%s)'
                cur.execute(query,(player_id,name,matches,innings,runs,avg))
                st.success("Player inserted Successfully ✅")
                
                st.write("### 📊 Player Details")
                st.write({
                    "ID": player_id,
                    "Name": name,
                    "Matches": matches,
                    "Innings": innings,
                    "Runs": runs,
                    "Average": avg
                })

            except Exception as e:
                st.error(f'Error:{e}') 
    elif selection=='Update player':
        player_id = st.number_input("Player ID", min_value=1)
        query=f'select * from stats where player_id={player_id}'
        df=pd.read_sql(query,conn)
        st.dataframe(df)

        name = st.text_input("Player Name")
        matches = st.number_input("Matches", min_value=0, step=1, value=None)
        innings = st.number_input("Innings", min_value=0, step=1, value=None)
        runs = st.number_input("Runs", min_value=0, step=1, value=None)
        avg = st.number_input("Average", min_value=0.0, step=0.01, value=None)

        if st.button("Update"):

            update_fields = []
            values = []

            if name:
                update_fields.append("name = %s")
                values.append(name)

            if matches is not None:
                update_fields.append("matches = %s")
                values.append(matches)

            if innings is not None:
                update_fields.append("innings = %s")
                values.append(innings)

            if runs is not None:
                update_fields.append("runs = %s")
                values.append(runs)

            if avg is not None:
                update_fields.append("avg = %s")
                values.append(avg)

            if update_fields:
                query = f"""
                    UPDATE stats
                    SET {', '.join(update_fields)}
                    WHERE player_id = %s
                """
                values.append(player_id)
                cur.execute(query, values)
                

                st.success("Updated Successfully ✅")
            else:
                st.warning("No fields selected to update")

    
    elif selection=='Delete Player':
        st.subheader("❌ Delete Player")

        delete_id = st.number_input("Enter Player ID to Delete", step=1, key="delete")
        query=f'select * from stats where player_id={delete_id}'
        df=pd.read_sql(query,conn)
        st.dataframe(df)

        if st.button("Delete Player"):
            
            cur.execute(f"DELETE FROM stats WHERE player_id={delete_id}") 
            st.success("Deleted Successfully ✅")
            st.rerun() 