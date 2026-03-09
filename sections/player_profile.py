import requests
import streamlit as st 
import pandas as pd
from config import Config

def profile():
    search=st.text_input('enter player name')

    if search:
        url = f'https://cricbuzz-cricket.p.rapidapi.com/stats/v1/player/search'

        headers = {
         "x-rapidapi-key": Config.RAPIDAPI_KEY,
        "x-rapidapi-host": Config.RAPIDAPI_HOST
        }

        querystring = {"plrN": search}

        response = requests.get(url, headers=headers, params=querystring)

        data=response.json()

        d1={}
        if len(data['player']) >1:
            st.subheader(f'Found {len(data['player'])} players matching {search}')
            for i in range(0,len(data['player'])):
                # print(f'{data['player'][i]['name']},{data['player'][i]['teamName']}')
                string=f'{data['player'][i]['name']},{data['player'][i]['teamName']}'
                id=data['player'][i]['id']
                d1[string]=id
            selection=st.selectbox('choose',d1)
        
            player_id=d1[selection]

        #    calling player info api
            if player_id:
                url = f"https://cricbuzz-cricket.p.rapidapi.com/stats/v1/player/{player_id}"

                headers = {
               "x-rapidapi-key": Config.RAPIDAPI_KEY,
                "x-rapidapi-host": Config.RAPIDAPI_HOST
                }

                response = requests.get(url, headers=headers)

                player=response.json()#player info

                st.header(f'{player['name']} : Profile')
                col1,col2=st.columns(2)
                with col1:
                    st.image(player['image'],caption={player['name']},width=200)
                with col2:
                    st.subheader(player['name'])
                    st.write(f'Nickname:{player['nickName']}')


                # st.write(f'role:{player['role']}')
                # st.write(f'nation:{player['intlTeam']}')
                # st.write(f'teams:{player['teams']}')
                # Tabs
                tab1, tab2, tab3 = st.tabs(["👤 Profile", "🏏 Batting Stats", "🎯 Bowling Stats"])

        # ---------------- PROFILE TAB ----------------
                with tab1:
                    st.subheader("🎯 Personal Information")

                    col1, col2, col3 = st.columns(3)

            # Column 1
                    with col1:
                        st.markdown("### 🏏 Cricket Details")
                        st.write(f"*Role:* {player['name']}")
                        st.write(f"*Batting:* {player['bat']}")
                        st.write(f"*Bowling:* {player.get('bowl')}")
                        st.write(f"*International Team:* {player['intlTeam']}")

            # Column 2
                    with col2:
                        st.markdown("### 📍 Personal Details")
                        st.write(f"*Date of Birth:* {player.get('DoB')} ")
                        st.write(f"*Birth Place:* {player.get('birthPlace')}")
                        st.write(f"*Height:* {player.get('height')}")

            # Column 3
                    with col3:
                        st.markdown("### 🏆 Teams Played For")
                        teams=player['teams'].split(",")
                        for team in teams:
                            st.write(f'{team}')


        # ---------------- BATTING TAB ----------------
                with tab2:
                    try:
                        url = f"https://cricbuzz-cricket.p.rapidapi.com/stats/v1/player/{player_id}/batting"

                        headers = {
                        "x-rapidapi-key": Config.RAPIDAPI_KEY,
                        "x-rapidapi-host": Config.RAPIDAPI_HOST
                        }

                        response = requests.get(url, headers=headers)
                        batting_stats = response.json() if response else {}

                        values = batting_stats.get("values", [])
                        headers_list = batting_stats.get("headers", [])

                        rows = []

                        for item in values:
                            rows.append(item.get("values", []))

                        if rows and headers_list:
                            df1 = pd.DataFrame(rows, columns=headers_list)
                            st.subheader("Batting Career Statistics")
                            st.dataframe(df1)
                        else:
                            st.info("No batting statistics available.")

                    except Exception as e:
                        st.error("Unable to load batting stats.")
                        st.write(e)


                # ---------------- BOWLING TAB ----------------
                with tab3:
                    try:
                        url = f"https://cricbuzz-cricket.p.rapidapi.com/stats/v1/player/{player_id}/bowling"

                        headers = {
                        "x-rapidapi-key": Config.RAPIDAPI_KEY,
                         "x-rapidapi-host": Config.RAPIDAPI_HOST
                        }

                        response = requests.get(url, headers=headers)
                        bowling_stats = response.json() if response else {}

                        values = bowling_stats.get("values", [])
                        headers_list = bowling_stats.get("headers", [])

                        rows = []

                        for item in values:
                            rows.append(item.get("values", []))

                        if rows and headers_list:
                            df2 = pd.DataFrame(rows, columns=headers_list)
                            st.subheader("Bowling Career Statistics")
                            st.dataframe(df2)
                        else:
                            st.info("No bowling statistics available.")

                    except Exception as e:
                        st.error("Unable to load bowling stats.")
                        st.write(e)
        else:
            player_id=data['player'][0]['id']

            if player_id:
                url = f"https://cricbuzz-cricket.p.rapidapi.com/stats/v1/player/{player_id}"

                headers = {
                "x-rapidapi-key": Config.RAPIDAPI_KEY,
                "x-rapidapi-host": Config.RAPIDAPI_HOST
                }

                response = requests.get(url, headers=headers)

                player=response.json()#player info

                st.header(f'{player['name']} : Profile')
                col1,col2=st.columns(2)
                with col1:
                    st.image(player['image'],caption={player['name']},width=200)
                with col2:
                    st.subheader(player['name'])
                    st.write(f'Nickname:{player['nickName']}')


                # st.write(f'role:{player['role']}')
                # st.write(f'nation:{player['intlTeam']}')
                # st.write(f'teams:{player['teams']}')
                # Tabs
                tab1, tab2, tab3 = st.tabs(["👤 Profile", "🏏 Batting Stats", "🎯 Bowling Stats"])

        # ---------------- PROFILE TAB ----------------
                with tab1:
                    st.subheader("🎯 Personal Information")

                    col1, col2, col3 = st.columns(3)

            # Column 1
                    with col1:
                        st.markdown("### 🏏 Cricket Details")
                        st.write(f"*Role:* {player['name']}")
                        st.write(f"*Batting:* {player['bat']}")
                        st.write(f"*Bowling:* {player.get('bowl')}")
                        st.write(f"*International Team:* {player['intlTeam']}")

            # Column 2
                    with col2:
                        st.markdown("### 📍 Personal Details")
                        st.write(f"*Date of Birth:* {player.get('DoB')} ")
                        st.write(f"*Birth Place:* {player.get('birthPlace')}")
                        st.write(f"*Height:* {player.get('height')}")

            # Column 3
                    with col3:
                        st.markdown("### 🏆 Teams Played For")
                        teams=player['teams'].split(",")
                        for team in teams:
                            st.write(f'{team}')



    # ---------------- BATTING TAB ----------------
                with tab2:
                    try:
                        url = f"https://cricbuzz-cricket.p.rapidapi.com/stats/v1/player/{player_id}/batting"

                        headers = {
                        "x-rapidapi-key": Config.RAPIDAPI_KEY,
                        "x-rapidapi-host": Config.RAPIDAPI_HOST
                        }

                        response = requests.get(url, headers=headers)
                        batting_stats = response.json() if response else {}

                        values = batting_stats.get("values", [])
                        headers_list = batting_stats.get("headers", [])

                        rows = []

                        for item in values:
                            rows.append(item.get("values", []))

                        if rows and headers_list:
                            df1 = pd.DataFrame(rows, columns=headers_list)
                            st.subheader("Batting Career Statistics")
                            st.dataframe(df1)
                        else:
                            st.info("No batting statistics available.")

                    except Exception as e:
                        st.error("Unable to load batting stats.")
                        st.write(e)


                # ---------------- BOWLING TAB ----------------
                with tab3:
                    try:
                        url = f"https://cricbuzz-cricket.p.rapidapi.com/stats/v1/player/{player_id}/bowling"

                        headers = {
                       "x-rapidapi-key": Config.RAPIDAPI_KEY,
                        "x-rapidapi-host": Config.RAPIDAPI_HOST
                        }

                        response = requests.get(url, headers=headers)
                        bowling_stats = response.json() if response else {}

                        values = bowling_stats.get("values", [])
                        headers_list = bowling_stats.get("headers", [])

                        rows = []

                        for item in values:
                            rows.append(item.get("values", []))

                        if rows and headers_list:
                            df2 = pd.DataFrame(rows, columns=headers_list)
                            st.subheader("Bowling Career Statistics")
                            st.dataframe(df2)
                        else:
                            st.info("No bowling statistics available.")

                    except Exception as e:
                        st.error("Unable to load bowling stats.")
                        st.write(e)

