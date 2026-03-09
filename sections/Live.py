import requests
import streamlit as st
import json
import pandas as pd
from config import Config

def show_live_matches():
    st.header("Cricbuzz") #title
    

    url = "https://cricbuzz-cricket.p.rapidapi.com/matches/v1/recent"

    
    headers = {
            "x-rapidapi-key": Config.RAPIDAPI_KEY,
            "x-rapidapi-host": Config.RAPIDAPI_HOST
        }


    response = requests.get(url, headers=headers)

    data=(response.json())


    # list of filters
    filters=data['filters']['matchType']


    # selection= st.radio("select",filters)
    # if selection =='International':
    #     series=data['typeMatches'][0]['seriesMatches']
    # elif selection =='League':
    #     series=data['typeMatches'][1]['seriesMatches']
    # elif selection =='Domestic':
    #     series=data['typeMatches'][2]['seriesMatches']
    # elif selection =='Women':
    #     series=data['typeMatches'][3]['seriesMatches']

    series =data['typeMatches'][0]['seriesMatches']
    # iterating series
    s={}
    for i in range(0,len(series)):
        matches=series[i]['seriesAdWrapper']['matches']
        #iterating matches 
        for match in matches:
            match_info=match['matchInfo']
            team1=match_info['team1']['teamName']
            team2=match_info['team2']['teamName']
            series_name=match_info['seriesName']
            string=f'{team1} vs {team2}, {series_name}'
            s[string]= match
            


    selection=st.selectbox('choose',s)


    st.subheader(f'🏏{selection}📊')

    col1,col2=st.columns(2)
    match=s[selection]
    match_info=match['matchInfo']
    match_id=match_info['matchId']
    with col1:
        
        st.write(f'Match:{match_info['matchDesc']}')
        st.write(f'Format:{match_info['matchFormat']}')
        st.write(f'Venue:{match_info['venueInfo']['ground']}⛱')
        st.write(f'City:{match_info['venueInfo']['city']}')
        st.write(f'Status:{match_info['status']}')

    with col2:
        st.write(f'Series:{match_info['seriesName']}🏏')   

    st.subheader('Current Score')
    match_score=match.get('matchScore',{})
    col1,col2 = st.columns(2)
    with col1:
        # team1_runs=match_score['team1Score']['inngs1']['runs']
        # team1_wickets=match_score['team1Score']['inngs1']['wickets']
        # overs=match_score['team1Score']['inngs1']['overs']
        # st.write(f'{match_info['team1']['teamSName']}:{team1_runs}/{team1_wickets}')
        # st.write(f'{overs} overs')
        team1_score = match_score.get("team1Score", {}).get("inngs1", {})

        team1_runs = team1_score.get("runs", 0)
        team1_wickets = team1_score.get("wickets", 0)
        overs = team1_score.get("overs", "0")

        team1_name = match_info.get("team1", {}).get("teamSName", "Unknown Team")

        st.write(f"{team1_name}: {team1_runs}/{team1_wickets}")
        st.write(f"{overs} overs")

    with col2:
        # team2_runs=match_score['team2Score']['inngs1']['runs']
        # team2_wickets=match_score.get('team2Score',{}).get('inngs1',{}).get('wickets',0)
        # overs=match_score['team2Score']['inngs1']['overs']
        # st.write(f'{match_info['team2']['teamSName']}:{team2_runs}/{team2_wickets}')
        # st.write(f'{overs} overs')
        team2_score = match_score.get("team2Score", {}).get("inngs1", {})

        team2_runs = team2_score.get("runs", 0)
        team2_wickets = team2_score.get("wickets", 0)
        overs = team2_score.get("overs", "0")

        team2_name = match_info.get("team2", {}).get("teamSName", "Unknown Team")

        st.write(f"{team2_name}: {team2_runs}/{team2_wickets}")
        st.write(f"{overs} overs")
    

    st.write(match_info['status']) 

    st.header('Detailed Scorecard')

    # fetching detailed scorecard from scorecard api

    url = f"https://cricbuzz-cricket.p.rapidapi.com/mcenter/v1/{match_id}/scard"

    
    headers = {
	"x-rapidapi-key": Config.RAPIDAPI_KEY,
    "x-rapidapi-host": Config.RAPIDAPI_HOST
}


    response = requests.get(url, headers=headers)

    score_card=response.json()

    # score_card['scorecard'][0]
    # batters_list=score_card['scorecard'][0]['batsman']

    # df = pd.DataFrame(batters_list)
    # df = df[["name", "runs", "balls", "sixes", "fours", "strkrate", "outdec"]]

    # bowlers_list=score_card['scorecard'][0]['bowler']
    # df1 = pd.DataFrame(bowlers_list)
    # df1 = df1[['name','overs','maidens','runs','wickets','economy']]

    # TEAM 1
    team1_name = match_info.get('team1', {}).get('teamName', 'Team 1')

    with st.expander(team1_name):

        scorecard = score_card.get('scorecard', [])

        if len(scorecard) > 0:

        # -------- Batting --------
            batters_list = scorecard[0].get('batsman', [])
            df = pd.DataFrame(batters_list)

            if not df.empty:
                df = df[["name", "runs", "balls", "sixes", "fours", "strkrate", "outdec"]].copy()
            else:
                df = pd.DataFrame(columns=["name", "runs", "balls", "sixes", "fours", "strkrate", "outdec"])

        # -------- Bowling --------
            bowlers_list = scorecard[0].get('bowler', [])
            df1 = pd.DataFrame(bowlers_list)

            if not df1.empty:
                df1 = df1[["name", "overs", "maidens", "runs", "wickets", "economy"]].copy()
            else:
                df1 = pd.DataFrame(columns=["name", "overs", "maidens", "runs", "wickets", "economy"])

            st.subheader("Batting")
            st.dataframe(df)

            st.subheader("Bowling")
            st.dataframe(df1)

        else:
            st.write("No scorecard data available")


# TEAM 2
    team2_name = match_info.get('team2', {}).get('teamName', 'Team 2')

    with st.expander(team2_name):

        scorecard = score_card.get('scorecard', [])

        if len(scorecard) > 1:

            # -------- Batting --------
            batters_list = scorecard[1].get('batsman', [])
            df = pd.DataFrame(batters_list)

            if not df.empty:
                df = df[["name", "runs", "balls", "sixes", "fours", "strkrate", "outdec"]].copy()
            else:
                df = pd.DataFrame(columns=["name", "runs", "balls", "sixes", "fours", "strkrate", "outdec"])

            # -------- Bowling --------
            bowlers_list = scorecard[1].get('bowler', [])
            df1 = pd.DataFrame(bowlers_list)

            if not df1.empty:
                df1 = df1[["name", "overs", "maidens", "runs", "wickets", "economy"]].copy()
            else:
                df1 = pd.DataFrame(columns=["name", "overs", "maidens", "runs", "wickets", "economy"])

            st.subheader("Batting")
            st.dataframe(df)

            st.subheader("Bowling")
            st.dataframe(df1)

        else:
            st.write("No scorecard data available")
