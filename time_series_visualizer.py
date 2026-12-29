import calendar
import matplotlib.pyplot as plt
import pandas as pd
import seaborn as sns
from pandas.plotting import register_matplotlib_converters
register_matplotlib_converters()

# Import data, parsing dates and using them as the index
df = pd.read_csv('fcc-forum-pageviews.csv', parse_dates=['date'], index_col='date')

# Clean data: drop the top and bottom 2.5% of days
df = df[df['value'].between(df['value'].quantile(0.025), df['value'].quantile(0.975))]


def draw_line_plot():
    # Draw line plot
    df_line = df.copy()

    fig, ax = plt.subplots(figsize=(16, 5))
    ax.plot(df_line.index, df_line['value'], color='#d62728', linewidth=1)
    ax.set_title('Daily freeCodeCamp Forum Page Views 5/2016-12/2019')
    ax.set_xlabel('Date')
    ax.set_ylabel('Page Views')

    # Save image and return fig (don't change this part)
    fig.savefig('line_plot.png')
    return fig

def draw_bar_plot():
    # Copy and modify data for monthly bar plot
    df_bar = df.copy()
    df_bar['year'] = df_bar.index.year
    df_bar['month'] = df_bar.index.month
    df_bar = df_bar.groupby(['year', 'month'])['value'].mean().unstack()
    df_bar = df_bar.reindex(columns=range(1, 13))
    df_bar.columns = list(calendar.month_name)[1:]

    # Draw bar plot
    fig, ax = plt.subplots(figsize=(8, 7))
    df_bar.plot(kind='bar', ax=ax, color=sns.color_palette('husl', 12))
    ax.set_xlabel('Years')
    ax.set_ylabel('Average Page Views')
    ax.legend(title='Months')
    fig.tight_layout()

    # Save image and return fig (don't change this part)
    fig.savefig('bar_plot.png')
    return fig

def draw_box_plot():
    # Prepare data for box plots (this part is done!)
    df_box = df.copy()
    df_box.reset_index(inplace=True)
    df_box['year'] = [d.year for d in df_box.date]
    df_box['month'] = [d.strftime('%b') for d in df_box.date]

    # Draw box plots (using Seaborn)
    month_order = list(calendar.month_abbr)[1:]
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(20, 7))

    sns.boxplot(data=df_box, x='year', y='value', fliersize=2, ax=ax1)
    ax1.set_title('Year-wise Box Plot (Trend)')
    ax1.set_xlabel('Year')

    sns.boxplot(data=df_box, x='month', y='value',
                order=month_order, fliersize=2, ax=ax2)
    ax2.set_title('Month-wise Box Plot (Seasonality)')
    ax2.set_xlabel('Month')

    for ax in (ax1, ax2):
        ax.set_ylabel('Page Views')
        ax.set_ylim(0, 200000)
        ax.set_yticks(range(0, 200001, 20000))
    fig.tight_layout()

    # Save image and return fig (don't change this part)
    fig.savefig('box_plot.png')
    return fig