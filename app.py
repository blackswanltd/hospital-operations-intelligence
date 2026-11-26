import streamlit as st
import pandas as pd
import plotly.express as px
from analytics import load, summary

st.set_page_config(page_title='Hospital Operations Intelligence',layout='wide')
st.title('Hospital Operations Intelligence')
st.caption('Synthetic demonstration data • Instrument readiness is not a measure of actual surgery delays.')
with load() as db:
    data=pd.read_sql_query('SELECT * FROM cases',db)
    dept=st.sidebar.selectbox('Department',['All']+sorted(data.department.unique().tolist()))
    start=st.sidebar.date_input('Start date',pd.to_datetime(data.date.min()).date())
    end=st.sidebar.date_input('End date',pd.to_datetime(data.date.max()).date())
    if start>end:
        st.error('Start date must precede end date.'); st.stop()
    n,on,trays=summary(db,dept,str(start),str(end))
    filtered=data[(data.date>=str(start))&(data.date<=str(end))].copy()
    if dept!='All': filtered=filtered[filtered.department==dept].copy()
    a,b,c,d=st.columns(4)
    a.metric('Cases',n); b.metric('On-time readiness',f'{on/n:.1%}' if n else 'N/A'); c.metric('Late readiness',n-on); d.metric('Trays',trays)
    if not n:
        st.info('No matching cases.'); st.stop()
    filtered['on_time']=filtered.minutes_before_case.ge(0)
    grouped=filtered.groupby('department',as_index=False).on_time.mean(); grouped['readiness_pct']=grouped.on_time*100
    st.plotly_chart(px.bar(grouped,x='department',y='readiness_pct',labels={'readiness_pct':'On-time readiness (%)'}),use_container_width=True)
    daily=filtered.groupby('date',as_index=False).on_time.mean(); daily['readiness_pct']=daily.on_time*100
    st.plotly_chart(px.line(daily,x='date',y='readiness_pct',markers=True),use_container_width=True)
    st.dataframe(filtered,use_container_width=True)
    st.download_button('Download filtered records',filtered.to_csv(index=False),'filtered_cases.csv','text/csv')
