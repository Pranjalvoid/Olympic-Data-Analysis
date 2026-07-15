import streamlit as st
import pandas as pd
import preprocessor, helper
import plotly.express as px
import matplotlib.pyplot as plt
import seaborn as sns
import plotly.figure_factory as ff

# Page Configuration (Must be first)
st.set_page_config(page_title="Olympics Data Analysis", page_icon="🏅", layout="wide")

# Custom CSS Injection
def inject_custom_css():
    st.markdown("""
        <style>
        @import url('https://fonts.googleapis.com/css2?family=Outfit:wght@300;400;500;600;700;800&display=swap');
        
        html, body, [class*="css"], .stMarkdown {
            font-family: 'Outfit', sans-serif;
        }
        
        .metric-card {
            background: linear-gradient(135deg, #1E293B 0%, #0F172A 100%);
            border: 1px solid #334155;
            border-radius: 16px;
            padding: 24px;
            box-shadow: 0 10px 15px -3px rgba(0, 0, 0, 0.3), 0 4px 6px -4px rgba(0, 0, 0, 0.3);
            transition: all 0.3s cubic-bezier(0.4, 0, 0.2, 1);
            display: flex;
            align-items: center;
            gap: 20px;
            margin-bottom: 20px;
        }
        .metric-card:hover {
            transform: translateY(-4px);
            border-color: #F59E0B;
            box-shadow: 0 20px 25px -5px rgba(0, 0, 0, 0.4), 0 8px 10px -6px rgba(0, 0, 0, 0.4);
        }
        .metric-icon {
            font-size: 32px;
            background: rgba(245, 158, 11, 0.15);
            color: #F59E0B;
            border-radius: 12px;
            width: 60px;
            height: 60px;
            display: flex;
            align-items: center;
            justify-content: center;
            box-shadow: inset 0 0 10px rgba(245, 158, 11, 0.1);
        }
        .metric-info {
            display: flex;
            flex-direction: column;
        }
        .metric-label {
            font-size: 13px;
            color: #94A3B8;
            font-weight: 600;
            text-transform: uppercase;
            letter-spacing: 0.05em;
        }
        .metric-value {
            font-size: 28px;
            font-weight: 800;
            color: #F8FAFC;
            line-height: 1.2;
        }
        
        section[data-testid="stSidebar"] {
            background-color: #0B1329 !important;
            border-right: 1px solid #1E293B;
        }
        
        h1, h2, h3 {
            font-weight: 700 !important;
            color: #F8FAFC !important;
            letter-spacing: -0.02em;
        }
        
        div[data-baseweb="select"] {
            border-radius: 8px !important;
        }
        </style>
    """, unsafe_allow_html=True)

inject_custom_css()

# Helper to style Plotly charts
def style_plotly_chart(fig, is_line=True):
    fig.update_layout(
        template="plotly_dark",
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)",
        font_family="'Outfit', sans-serif",
        font_color="#F8FAFC",
        xaxis=dict(
            showgrid=True,
            gridcolor="#334155",
            linecolor="#334155",
            zeroline=False
        ),
        yaxis=dict(
            showgrid=True,
            gridcolor="#334155",
            linecolor="#334155",
            zeroline=False
        ),
        margin=dict(t=40, b=40, l=40, r=40),
        hovermode="x unified"
    )
    if is_line:
        fig.update_traces(line=dict(width=3))
    return fig

df = pd.read_csv("https://huggingface.co/datasets/pranjalvoid/olympics-dataset/resolve/main/athlete_events.csv")
region_df = pd.read_csv("https://huggingface.co/datasets/pranjalvoid/olympics-dataset/resolve/main/noc_regions.csv")

df = preprocessor.preprocess(df, region_df)

st.sidebar.title("Olympics Analysis")
st.sidebar.image('https://e7.pngegg.com/pngimages/1020/402/png-clipart-2024-summer-olympics-brand-circle-area-olympic-rings-olympics-logo-text-sport.png')
user_menu = st.sidebar.radio(
    'Select an Option',
    ('Medal Tally', 'Overall Analysis', 'Country-wise Analysis', 'Athlete wise Analysis')
)

if user_menu == 'Medal Tally':
    st.sidebar.header("Medal Tally")
    years, country = helper.country_year_list(df)

    selected_year = st.sidebar.selectbox("Select Year", years)
    selected_country = st.sidebar.selectbox("Select Country", country)

    medal_tally = helper.fetch_medal_tally(df, selected_year, selected_country)
    if selected_year == 'Overall' and selected_country == 'Overall':
        st.title("Overall Tally")
    if selected_year != 'Overall' and selected_country == 'Overall':
        st.title("Medal Tally in " + str(selected_year) + " Olympics")
    if selected_year == 'Overall' and selected_country != 'Overall':
        st.title(selected_country + " overall performance")
    if selected_year != 'Overall' and selected_country != 'Overall':
        st.title(selected_country + " performance in " + str(selected_year) + " Olympics")
    st.dataframe(medal_tally, use_container_width=True)

if user_menu == 'Overall Analysis':
    editions = df['Year'].unique().shape[0] - 1
    cities = df['City'].unique().shape[0]
    sports = df['Sport'].unique().shape[0]
    events = df['Event'].unique().shape[0]
    athletes = df['Name'].unique().shape[0]
    nations = df['region'].unique().shape[0]

    st.title("Top Statistics")
    col1, col2, col3 = st.columns(3)
    with col1:
        st.markdown(f"""
            <div class="metric-card">
                <div class="metric-icon">📅</div>
                <div class="metric-info">
                    <div class="metric-label">Editions</div>
                    <div class="metric-value">{editions}</div>
                </div>
            </div>
        """, unsafe_allow_html=True)
    with col2:
        st.markdown(f"""
            <div class="metric-card">
                <div class="metric-icon">📍</div>
                <div class="metric-info">
                    <div class="metric-label">Hosts (Cities)</div>
                    <div class="metric-value">{cities}</div>
                </div>
            </div>
        """, unsafe_allow_html=True)
    with col3:
        st.markdown(f"""
            <div class="metric-card">
                <div class="metric-icon">🏆</div>
                <div class="metric-info">
                    <div class="metric-label">Sports</div>
                    <div class="metric-value">{sports}</div>
                </div>
            </div>
        """, unsafe_allow_html=True)

    col1, col2, col3 = st.columns(3)
    with col1:
        st.markdown(f"""
            <div class="metric-card">
                <div class="metric-icon">🎯</div>
                <div class="metric-info">
                    <div class="metric-label">Events</div>
                    <div class="metric-value">{events}</div>
                </div>
            </div>
        """, unsafe_allow_html=True)
    with col2:
        st.markdown(f"""
            <div class="metric-card">
                <div class="metric-icon">🌍</div>
                <div class="metric-info">
                    <div class="metric-label">Nations</div>
                    <div class="metric-value">{nations}</div>
                </div>
            </div>
        """, unsafe_allow_html=True)
    with col3:
        st.markdown(f"""
            <div class="metric-card">
                <div class="metric-icon">🏃</div>
                <div class="metric-info">
                    <div class="metric-label">Athletes</div>
                    <div class="metric-value">{athletes}</div>
                </div>
            </div>
        """, unsafe_allow_html=True)

    nations_over_time = helper.data_over_time(df, 'region')
    fig = px.line(nations_over_time, x="Edition", y="region", color_discrete_sequence=['#F59E0B'])
    fig = style_plotly_chart(fig)
    st.title("Participating Nations over the years")
    st.plotly_chart(fig, use_container_width=True)

    events_over_time = helper.data_over_time(df, 'Event')
    fig = px.line(events_over_time, x="Edition", y="Event", color_discrete_sequence=['#10B981'])
    fig = style_plotly_chart(fig)
    st.title("Events over the years")
    st.plotly_chart(fig, use_container_width=True)

    athlete_over_time = helper.data_over_time(df, 'Name')
    fig = px.line(athlete_over_time, x="Edition", y="Name", color_discrete_sequence=['#3B82F6'])
    fig = style_plotly_chart(fig)
    st.title("Athletes over the years")
    st.plotly_chart(fig, use_container_width=True)

    st.title("No. of Events over time (Every Sport)")
    plt.style.use('dark_background')
    fig, ax = plt.subplots(figsize=(20, 20))
    fig.patch.set_facecolor('#0F172A')
    ax.set_facecolor('#1E293B')
    x_duplicates = df.drop_duplicates(['Year', 'Sport', 'Event'])
    pivot_df = x_duplicates.pivot_table(index='Sport', columns='Year', values='Event', aggfunc='count').fillna(0).astype('int')
    ax = sns.heatmap(pivot_df, annot=True, cmap="YlOrBr", fmt="d", cbar=False,
                     annot_kws={"size": 8, "fontname": "Outfit"},
                     linewidths=.5, linecolor="#0F172A")
    plt.xticks(fontsize=12, fontname="Outfit", color="#F8FAFC")
    plt.yticks(fontsize=12, fontname="Outfit", color="#F8FAFC")
    plt.xlabel("Year", fontsize=14, fontname="Outfit", color="#94A3B8")
    plt.ylabel("Sport", fontsize=14, fontname="Outfit", color="#94A3B8")
    st.pyplot(fig)

    st.title("Most successful Athletes")
    sport_list = df['Sport'].unique().tolist()
    sport_list.sort()
    sport_list.insert(0, 'Overall')

    selected_sport = st.selectbox('Select a Sport', sport_list)
    x = helper.most_successful(df, selected_sport)
    st.dataframe(x, use_container_width=True)

if user_menu == 'Country-wise Analysis':
    st.sidebar.title('Country-wise Analysis')

    country_list = df['region'].dropna().unique().tolist()
    country_list.sort()

    selected_country = st.sidebar.selectbox('Select a Country', country_list)

    country_df = helper.yearwise_medal_tally(df, selected_country)
    fig = px.line(country_df, x="Year", y="Medal", color_discrete_sequence=['#F59E0B'])
    fig = style_plotly_chart(fig)
    st.title(selected_country + " Medal Tally over the years")
    st.plotly_chart(fig, use_container_width=True)

    st.title(selected_country + " excels in the following sports")
    pt = helper.country_event_heatmap(df, selected_country)
    plt.style.use('dark_background')
    fig, ax = plt.subplots(figsize=(20, 20))
    fig.patch.set_facecolor('#0F172A')
    ax.set_facecolor('#1E293B')
    ax = sns.heatmap(pt, annot=True, cmap="YlOrBr", fmt="g", cbar=False,
                     annot_kws={"size": 10, "fontname": "Outfit"},
                     linewidths=.5, linecolor="#0F172A")
    plt.xticks(fontsize=12, fontname="Outfit", color="#F8FAFC")
    plt.yticks(fontsize=12, fontname="Outfit", color="#F8FAFC")
    plt.xlabel("Year", fontsize=14, fontname="Outfit", color="#94A3B8")
    plt.ylabel("Sport", fontsize=14, fontname="Outfit", color="#94A3B8")
    st.pyplot(fig)

    st.title("Top 10 athletes of " + selected_country)
    top10_df = helper.most_successful_countrywise(df, selected_country)
    st.dataframe(top10_df, use_container_width=True)

if user_menu == 'Athlete wise Analysis':
    athlete_df = df.drop_duplicates(subset=['Name', 'region'])

    x1 = athlete_df['Age'].dropna()
    x2 = athlete_df[athlete_df['Medal'] == 'Gold']['Age'].dropna()
    x3 = athlete_df[athlete_df['Medal'] == 'Silver']['Age'].dropna()
    x4 = athlete_df[athlete_df['Medal'] == 'Bronze']['Age'].dropna()

    fig = ff.create_distplot([x1, x2, x3, x4], ['Overall Age', 'Gold Medalist', 'Silver Medalist', 'Bronze Medalist'],
                             show_hist=False, show_rug=False, colors=['#94A3B8', '#F59E0B', '#C0C0C0', '#CD7F32'])
    fig = style_plotly_chart(fig, is_line=False)
    fig.update_layout(autosize=False, width=1000, height=600)
    st.title("Distribution of Age")
    st.plotly_chart(fig, use_container_width=True)

    x_list = []
    name_list = []
    famous_sports = ['Basketball', 'Judo', 'Football', 'Tug-Of-War', 'Athletics',
                     'Swimming', 'Badminton', 'Sailing', 'Gymnastics',
                     'Art Competitions', 'Handball', 'Weightlifting', 'Wrestling',
                     'Water Polo', 'Hockey', 'Rowing', 'Fencing',
                     'Shooting', 'Boxing', 'Taekwondo', 'Cycling', 'Diving', 'Canoeing',
                     'Tennis', 'Golf', 'Softball', 'Archery',
                     'Volleyball', 'Synchronized Swimming', 'Table Tennis', 'Baseball',
                     'Rhythmic Gymnastics', 'Rugby Sevens',
                     'Beach Volleyball', 'Triathlon', 'Rugby', 'Polo', 'Ice Hockey']
    for sport in famous_sports:
        temp_df = athlete_df[athlete_df['Sport'] == sport]
        x_list.append(temp_df[temp_df['Medal'] == 'Gold']['Age'].dropna())
        name_list.append(sport)

    fig = ff.create_distplot(x_list, name_list, show_hist=False, show_rug=False)
    fig = style_plotly_chart(fig, is_line=False)
    fig.update_layout(autosize=False, width=1000, height=600)
    st.title("Distribution of Age wrt Sports (Gold Medalist)")
    st.plotly_chart(fig, use_container_width=True)

    sport_list = df['Sport'].unique().tolist()
    sport_list.sort()
    sport_list.insert(0, 'Overall')

    st.title('Height Vs Weight')
    selected_sport = st.selectbox('Select a Sport', sport_list)
    temp_df = helper.weight_v_height(df, selected_sport)

    plt.style.use('dark_background')
    fig, ax = plt.subplots(figsize=(10, 6))
    fig.patch.set_facecolor('#0F172A')
    ax.set_facecolor('#1E293B')

    palette_colors = {'Gold': '#F59E0B', 'Silver': '#94A3B8', 'Bronze': '#CD7F32', 'No Medal': '#334155'}

    ax = sns.scatterplot(data=temp_df, x='Weight', y='Height', hue='Medal', style='Sex', s=60,
                         palette=palette_colors)
    plt.xticks(fontsize=10, fontname="Outfit", color="#F8FAFC")
    plt.yticks(fontsize=10, fontname="Outfit", color="#F8FAFC")
    plt.xlabel("Weight (kg)", fontsize=12, fontname="Outfit", color="#94A3B8")
    plt.ylabel("Height (cm)", fontsize=12, fontname="Outfit", color="#94A3B8")
    st.pyplot(fig)

    st.title("Men Vs Women Participation Over the Years")
    final = helper.men_vs_women(df)
    fig = px.line(final, x="Year", y=["Male", "Female"], color_discrete_sequence=['#3B82F6', '#EC4899'])
    fig = style_plotly_chart(fig)
    fig.update_layout(autosize=False, width=1000, height=600)
    st.plotly_chart(fig, use_container_width=True)
