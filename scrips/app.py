import streamlit as st
import pandas as pd
import preprocessor,helper
import matplotlib.pyplot as plt
import seaborn as sns
import plotly.express as px
import plotly.figure_factory as ff
import plotly.graph_objs as go

df = pd.read_csv('athlete_events.csv')
region_df = pd.read_csv('noc_regions.csv')

df=preprocessor.preprocess(df,region_df)

st.sidebar.title("Olympics Analysis")

user_menu = st.sidebar.radio(
    'Select an Option',
    ('Medal Tally','Overall Analysis','Country-wise Analysis',)
)

if user_menu == 'Medal Tally':

    st.sidebar.header("medal_tally")
    years,country = helper.country_year_list(df)

    selected_year = st.sidebar.selectbox("Select Years",years)
    selected_country = st.sidebar.selectbox("Select Country", country)

    medal_tally = helper.fetch_medal_tally(df,selected_year,selected_country)

    st.dataframe(medal_tally)




if user_menu == 'Overall Analysis':
    edition = df['Year'].unique().shape[0]-1
    cities = df['City'].unique().shape[0]
    sports = df['Sport'].unique().shape[0]
    events = df['Event'].unique().shape[0]
    athletes = df['Name'].unique().shape[0]
    nations= df['region'].unique().shape[0]
    st.title("Overall Analysis")
    col1,col2,col3 = st.columns(3)
    with col1:
        st.header("Edition")
        st.title(edition)

    with col2:
        st.header("Host")
        st.title(cities)

    with col3:
        st.header("Sports")
        st.title(sports)

    col1, col2, col3 = st.columns(3)
    with col1:
        st.header("Events")
        st.title(events)
    with col2:
        st.header("Athletes")
        st.title(athletes)
    with col3:
        st.header("Nations")
        st.title(nations)

    nation_over_time = helper.data_over_time(df,'region')
    plt.plot(
        nation_over_time["Year"], nation_over_time["count"]
    )
    plt.xlabel("Year")
    plt.ylabel("count")
    st.title("Participating nation over year")
    st.pyplot(plt)

    nation_over_time = helper.data_over_time(df, 'Event')
    plt.plot(
        nation_over_time["Year"], nation_over_time["count"]
    )
    plt.xlabel("Year")
    plt.ylabel("Event")
    st.title("Event over year")
    st.pyplot(plt)

    nation_over_time = helper.data_over_time(df, 'Athlete')
    plt.plot(
        nation_over_time["Year"], nation_over_time["count"]
    )
    plt.xlabel("Year")
    plt.ylabel("Athlete")
    st.title("Athlete over year")
    st.pyplot(plt)

    st.title("no of Event over year(Every Sport)")
    plt.figure(figsize=(20, 20))
    x = df.drop_duplicates(['Year', 'Sport', 'Event'])
    sns.heatmap(x.pivot_table(index='Sport', columns='Year', values='Event', aggfunc='count').fillna(0).astype('int'),
                annot=True)
    st.pyplot(plt)



    def most_successful(df, sport):

        temp_df = df.dropna(subset=['Medal'])

        if sport != 'Overall':
            temp_df = temp_df[temp_df['Sport'] == sport]

        x = temp_df['Name'].value_counts().reset_index()
        x.columns = ['Name', 'Medals']

        x = x.head(15).merge(df, on='Name', how='left')[['Name', 'Medals', 'Sport', 'region']].drop_duplicates('Name')

        return x



    st.title("Most Successful Athletes")

    sport_list = df['Sport'].unique().tolist()
    sport_list.sort()
    sport_list.insert(0, 'Overall')

    selected_sport = st.selectbox("Select Sport", sport_list)

    x = helper.most_successful(df, selected_sport)

    st.table(x)




if user_menu =="Country-wise Analysis":

    st.title('Country-wise Analysis')
    country_list = df['region'].dropna().unique().tolist()
    country_list.sort()

    selected_country = st.sidebar.selectbox("Select Country",country_list)


    country_df = helper.yearwise_medal_tally(df,selected_country)
    sns.lineplot(data=country_df, x='Year', y='Medal')
    plt.title(selected_country + "Medal Tally Overyear")
    st.pyplot(plt)


    st.title('Country-wise Analysis')
    pt = helper.country_event_heatmap(df,selected_country)
    fig,ax= plt.subplots(figsize=(20,20))
    ax= sns.heatmap(pt,annot=True)
    st.pyplot(fig)

    st.title("Top 10 athletes of " + selected_country)
    top10_df = helper.most_successful_countrywise(df, selected_country)
    st.table(top10_df)


if user_menu == "Athlete wise Analysis":

    athlete_df = df.drop_duplicates(subset=['Name', 'region'])

    x1 = athlete_df['Age'].dropna().tolist()

    x2 = athlete_df[athlete_df['Medal'] == 'Gold']['Age'].dropna().tolist()
    x3 = athlete_df[athlete_df['Medal'] == 'Silver']['Age'].dropna().tolist()
    x4 = athlete_df[athlete_df['Medal'] == 'Bronze']['Age'].dropna().tolist()
    fig = ff.create_distplot([x1, x2, x3, x4], ['Overall age', 'Gold Medalist', 'Silver Medalist', 'Bronze Medalist'],
                       show_hist=False)
    st.title("Distribution")
    st.plotly_chart(fig)














