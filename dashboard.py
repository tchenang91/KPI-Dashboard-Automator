"""KPI Dashboard Automator - Generates IT controlling dashboards from SQL."""
import pandas as pd
import plotly.graph_objects as go
from plotly.subplots import make_subplots
from datetime import datetime

def generate_demo_data():
    months = pd.date_range('2025-01', periods=12, freq='M')
    return pd.DataFrame({
        'Monat': months,
        'IT-Kostenquote (%)': [4.2,4.1,4.3,3.9,3.8,4.0,3.7,3.6,3.5,3.4,3.3,3.2],
        'Ticketlösung (Std)': [8.5,7.2,6.8,7.1,6.5,5.9,6.2,5.8,5.5,5.3,5.0,4.8],
        'Verfügbarkeit (%)': [99.1,99.3,98.8,99.5,99.7,99.2,99.8,99.6,99.9,99.5,99.7,99.8]
    })

def create_dashboard(df, output='kpi_report.html'):
    fig = make_subplots(rows=2, cols=2,
        subplot_titles=('IT-Kostenquote','Ticketlösungszeit','Systemverfügbarkeit','Trend'),
        specs=[[{},{}],[{},{}]])
    
    fig.add_trace(go.Scatter(x=df['Monat'],y=df['IT-Kostenquote (%)'],
        mode='lines+markers',name='Kostenquote',line=dict(color='#c9a84c',width=3)),row=1,col=1)
    fig.add_trace(go.Bar(x=df['Monat'],y=df['Ticketlösung (Std)'],
        name='Lösungszeit',marker_color='#2E86C1'),row=1,col=2)
    fig.add_trace(go.Scatter(x=df['Monat'],y=df['Verfügbarkeit (%)'],
        fill='tozeroy',name='Uptime',line=dict(color='#22c55e')),row=2,col=1)
    fig.add_trace(go.Indicator(mode="gauge+number",value=df['Verfügbarkeit (%)'].iloc[-1],
        gauge={'axis':{'range':[95,100]},'bar':{'color':'#c9a84c'}},
        title={'text':'Aktuell'}),row=2,col=2)
    
    fig.update_layout(template='plotly_dark',height=700,showlegend=False,
        title_text=f'IT-Controlling Dashboard — {datetime.now().strftime("%d.%m.%Y")}')
    fig.write_html(output)
    print(f'✓ Dashboard saved: {output}')

if __name__ == '__main__':
    df = generate_demo_data()
    create_dashboard(df)
