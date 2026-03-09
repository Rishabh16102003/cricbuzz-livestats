import streamlit as st 
import pandas as pd 
from db_connection import get_connection

conn=get_connection()
cur=conn.cursor()



def sql_queries():
    st.header('🏏 SQL Queries And analytics 📊')
    query_dict={
    'Find all players who represent India.'#Q1
        :'''select name,role,battingstyle,bowlingstyle from player_info
            where intlTeam='India' limit 20;''',
    'Show all cricket matches that were played in the last Few days.'#Q2
     :'''select team1,team2,seriesName,format,status,venue,city from matches
        order by date desc''',
    'List the top 10 highest run scorers in ODI cricket.':
       'select * from odi_batting order by runs desc limit 10', #Q3
    'Display all cricket venues that have a seating capacity of more than 25,000':
        '''SELECT ground,city,country,capacity
            FROM venue
            WHERE CAST(
            REPLACE(
            SUBSTRING(capacity FROM '^[0-9,]+'),',', '') AS INTEGER
            ) > 25000;''' , #Q4 
    'Calculate how many matches each team has won.':#Q5
        '''SELECT 
        split_part(status, ' won by', 1) AS team,
        COUNT(*) AS total_wins
        FROM matches
        WHERE status LIKE '%won by%'
        GROUP BY team
        ORDER BY total_wins DESC;''',
    'Count how many players belong to each playing role':#Q6
        'select role , count(role) from player_info group by role',
    'Find the highest individual batting score achieved in each cricket format':#Q7
        'select max(score)as highest,format from highest group by format;',
    'Show all cricket series that started in the year 2024':#Q8
    '''SELECT split_part(seriesname, ',', 1) AS name,
    startdate,matches - 1 AS matches,
    CASE 
        WHEN seriesname ILIKE '%tour of%' 
        THEN split_part(split_part(seriesname, 'tour of ', 2), ',', 1)
        ELSE NULL
            END AS host
            FROM series;''',
        'Find all-rounder players who have scored more than 1000 runs AND taken more than 50 wickets':
        '''select p.name, p.country,bat.runs,bowl.wickets,bat.format 
            from player p INNER JOIN batting_stats bat
            on p.playerid = bat.playerid INNER JOIN bowling_stats bowl on bat.playerid = bowl.playerid
            and bat.format = bowl.format where bowl.wickets>50 and bat.runs>1000 ''',
        'Get details of the last 20 completed matches.Show match description':#Q10
        ''' select team1,team2,split_part(status,'won by',1) as winner,
            split_part(status,'won by',2)as win_margin ,venue from matches
            where status like '%won by%'
            order by date desc limit 20;''',
         'Compare each player performance across different cricket formats.':#Q11
         '''SELECT 
            p.name,
            MAX(CASE WHEN b.format = 'TEST' THEN b.runs END) AS test_runs,
            MAX(CASE WHEN b.format = 'ODI'  THEN b.runs END) AS odi_runs,
            MAX(CASE WHEN b.format = 'T20'  THEN b.runs END) AS t20_runs,
            ROUND((COALESCE(MAX(CASE WHEN b.format = 'TEST' THEN b.avg END), 0) +
            COALESCE(MAX(CASE WHEN b.format = 'ODI'  THEN b.avg END), 0) +
            COALESCE(MAX(CASE WHEN b.format = 'T20'  THEN b.avg END), 0)
            )::numeric / 3
            ,2) AS total_avg
            FROM player p
            JOIN batting_stats b 
            ON p.playerid = b.playerid
            GROUP BY p.name
            ORDER BY total_avg DESC limit 20; ''',
        'Analyze each international team performance when playing at home versus playing away': #Q12
            '',
            'Identify batting partnerships where two consecutive batsmen':'',#q13
             'Examine bowling performance at different venues':'',#q14
             'Identify players who perform exceptionally well in close matches.':'',#q15
             'Track how players batting performance changes over different years':'',#q16
             'Investigate whether winning the toss gives teams an advantage in winning matches.':'',#Q17
             'choosing to bat first or bowl first':'',#Q18
             ' Find the most economical bowlers in limited-overs cricket (ODI and T20 formats)':'',#q19
             'Analyze how many matches each player has played in different cricket formats and their batting average in each format':'',#q20
             'Create a comprehensive Batting performance ranking system for players':'',#q21
             'Create a comprehensive Bowling performance ranking system for players':''#q22



        
    }

    selection=st.selectbox("choose",query_dict)
    st.subheader('Query🔎')
    # st.write(query_dict[selection])
    if selection=='Find all players who represent India.':
        df=pd.read_sql(query_dict[selection],conn)
        st.dataframe(df)

    elif selection=='Show all cricket matches that were played in the last Few days.':
        df=pd.read_sql(query_dict[selection],conn)
        st.dataframe(df)

    elif selection=='List the top 10 highest run scorers in ODI cricket.':
        df=pd.read_sql(query_dict[selection],conn)
        st.dataframe(df)

    elif selection=='Display all cricket venues that have a seating capacity of more than 25,000':
        df=pd.read_sql(query_dict[selection],conn)
        st.dataframe(df)

    elif selection=='Calculate how many matches each team has won.':
        df=pd.read_sql(query_dict[selection],conn)
        st.dataframe(df)  

    elif selection=='Count how many players belong to each playing role':
        df=pd.read_sql(query_dict[selection],conn)
        st.dataframe(df)      
    
    elif selection=='Find the highest individual batting score achieved in each cricket format':
        df=pd.read_sql(query_dict[selection],conn)
        st.dataframe(df)      

    elif selection=='Show all cricket series that started in the year 2024':
        df=pd.read_sql(query_dict[selection],conn)
        st.dataframe(df)

    elif selection=='Find all-rounder players who have scored more than 1000 runs AND taken more than 50 wickets':
        df=pd.read_sql(query_dict[selection],conn)
        st.dataframe(df)

    elif selection=='Get details of the last 20 completed matches.Show match description':
        df=pd.read_sql(query_dict[selection],conn)
        st.dataframe(df)

    elif selection=='Compare each player performance across different cricket formats.':
        df=pd.read_sql(query_dict[selection],conn)
        st.dataframe(df)

    elif selection=='Analyze each international team performance when playing at home versus playing away':
        teams=['India','New Zealand','Australia','England','West Indies','South Africa','Pakistan']
        country=st.selectbox("Choose Country",teams)
        country=country.upper()
        print(country)
        q1=f''' SELECT 
        COUNT(*) FILTER (WHERE winner = '{country}' AND host = '{country}') AS Home_wins,
        COUNT(*) FILTER (WHERE winner = '{country}' AND host <> '{country}') AS Away_wins
        FROM matchdesc;'''
        df=pd.read_sql(q1,conn)
        st.dataframe(df)

    elif selection=='Identify batting partnerships where two consecutive batsmen':
        q='''SELECT p1.name as p1name, p2.name as p2name,
        p1.runs + p2.runs AS partnership_runs
        FROM partnership p1
        JOIN partnership p2
        ON p1.innings = p2.innings
        AND p2.batting_position = p1.batting_position + 1
        WHERE p1.runs + p2.runs >= 100;'''
        df=pd.read_sql(q,conn)
        st.dataframe(df)

    elif selection=='Examine bowling performance at different venues':
        q='''select 
        name, count(*) as matches_played,sum(wickets) as wickets,
        round(AVG(economy::numeric),2) as avg_eco,venue
        from venuewisebowling
        group by name,venue 
        having count(*)>=3;'''
        df=pd.read_sql(q,conn)
        st.dataframe(df)

    elif selection=='Identify players who perform exceptionally well in close matches.':
        q='''select name ,runs,margin 
        from close_matches where runs in
        (select  max(runs) from close_matches group by matchid);'''
        df=pd.read_sql(q,conn)
        st.dataframe(df)
        
                        
    elif selection=='Track how players batting performance changes over different years':
        q='''
            select p.name,bys.runs,bys.avg,bys.year
            from players p 
            join batting_yearly_stats bys on
            p.playerid=bys.playerid
            where bys.matches>5;
            '''
        df=pd.read_sql(q,conn)
        st.dataframe(df)

    elif selection=='Investigate whether winning the toss gives teams an advantage in winning matches.':
        q='''select 
        ((select count(*) from tossanalysis
        where toss_winner = match_winner)::float/
        (select count(*) from tossanalysis)) * 100 as win_percentage;'''
        df=pd.read_sql(q,conn)
        st.dataframe(df)

    elif selection=='choosing to bat first or bowl first':
        q='''SELECT 
        decision,
        COUNT(*) FILTER (
        WHERE toss_winner = match_winner
        ) AS wins_after_specific_decision,
        ROUND(
        COUNT(*) FILTER (
            WHERE toss_winner = match_winner
        )::numeric
        /
        (
         SELECT COUNT(*) 
         FROM tossanalysis 
         WHERE toss_winner = match_winner
        ) * 100,
        2) AS decision_wise_percentage
        FROM tossanalysis
        GROUP BY decision
        ORDER BY decision;'''
        df=pd.read_sql(q,conn)
        st.dataframe(df)

    elif selection==' Find the most economical bowlers in limited-overs cricket (ODI and T20 formats)':
        q='''select p.name,sum(bs.wickets) as total_wickets,
            sum(bs.matches) as total_matches,
            round(avg(bs.economy)::numeric,2) as avg_economy
            from player p
            join bowling_stats bs
            on p.playerid=bs.playerid
            where role='Bowler' and format in ('ODI','T20')
            group by name
            order by avg_economy'''
        df=pd.read_sql(q,conn)
        st.dataframe(df)
    
    elif selection=='Analyze how many matches each player has played in different cricket formats and their batting average in each format':
        q='''SELECT 
            p.playerid,
            p.name,
            COALESCE(SUM(CASE WHEN b.format = 'TEST' THEN b.matches END), 0) AS test_matches,
            ROUND(MAX(CASE WHEN b.format = 'TEST' THEN b.avg END)::numeric, 2) AS test_avg,
            COALESCE(SUM(CASE WHEN b.format = 'ODI' THEN b.matches END), 0) AS odi_matches,
            ROUND(MAX(CASE WHEN b.format = 'ODI' THEN b.avg END)::numeric, 2) AS odi_avg,
            COALESCE(SUM(CASE WHEN b.format = 'T20' THEN b.matches END), 0) AS t20_matches,
            ROUND(MAX(CASE WHEN b.format = 'T20' THEN b.avg END)::numeric, 2) AS t20_avg
            FROM player p
            JOIN batting_stats b 
            ON p.playerid = b.playerid
            WHERE p.role IN ('Batsman', 'All Rounder')
        GROUP BY p.playerid, p.name
        Limit 20;'''
        df=pd.read_sql(q,conn)
        st.dataframe(df)

    elif selection=='Create a comprehensive Batting performance ranking system for players':
        q='''
            WITH batting AS (
                SELECT 
                    playerid,
                    SUM(runs) AS total_runs,
                    AVG(avg) AS batting_avg,
                    AVG(strikerate) AS strike_rate
                FROM batting_stats
                GROUP BY playerid
            )
            SELECT 
                p.playerid,
                p.name,
                COALESCE(b.total_runs,0) AS runs,
                ROUND(COALESCE(b.batting_avg,0)::numeric,2) AS batting_avg,
                ROUND(COALESCE(b.strike_rate,0)::numeric,2) AS strike_rate,
                -- 🎯 Batting Score
            round((
                    (COALESCE(b.total_runs,0) * 0.01) +
                    (COALESCE(b.batting_avg,0) * 0.5) +
                    (COALESCE(b.strike_rate,0) * 0.3)
                )::numeric,2) AS batting_score,
                -- 🏅 Rank
                RANK() OVER (
                    ORDER BY
                    (
                        (COALESCE(b.total_runs,0) * 0.01) +
                        (COALESCE(b.batting_avg,0) * 0.5) +
                        (COALESCE(b.strike_rate,0) * 0.3)
                    ) DESC
                ) AS batting_rank
            FROM player p
            LEFT JOIN batting b 
                ON p.playerid = b.playerid
            ORDER BY batting_rank limit 10; '''
        df=pd.read_sql(q,conn)
        st.dataframe(df)
    
    elif selection=='Create a comprehensive Bowling performance ranking system for players':
        q='''WITH bowling AS (
                SELECT 
                    playerid,
                    SUM(wickets) AS total_wickets,
                    AVG(avg) AS bowling_avg,
                    AVG(economy) AS economy_rate
                FROM bowling_stats
                GROUP BY playerid
            )
            SELECT 
                p.playerid,
                p.name,
                COALESCE(bl.total_wickets,0) AS wickets,
                ROUND(COALESCE(bl.bowling_avg,0)::numeric,2) AS bowling_avg,
                ROUND(COALESCE(bl.economy_rate,0)::numeric,2) AS economy_rate,
                -- 🎯 Bowling Score
                round((
                    (COALESCE(bl.total_wickets,0) * 2) +
                    ((50 - COALESCE(bl.bowling_avg,50)) * 0.5) +
                    ((6 - COALESCE(bl.economy_rate,6)) * 2)
                )::numeric,2) AS bowling_score,
                -- 🏅 Rank
                RANK() OVER (
                    ORDER BY
                    (
                        (COALESCE(bl.total_wickets,0) * 2) +
                        ((50 - COALESCE(bl.bowling_avg,50)) * 0.5) +
                        ((6 - COALESCE(bl.economy_rate,6)) * 2)
                    ) DESC
                ) AS bowling_rank
            FROM player p
            LEFT JOIN bowling bl 
                ON p.playerid = bl.playerid
            ORDER BY bowling_rank limit 10;'''
        df=pd.read_sql(q,conn)
        st.dataframe(df)



