import matplotlib.pyplot as plt

def create_bar_chart(categories, values, title="Bar Chart", ylabel="Amount ($)", colors=None):
    """
    Create a bar chart
    
    Args:
        categories: List of category names
        values: List of values for each category
        title: Chart title
        ylabel: Y-axis label
        colors: List of colors for bars (optional)
    
    Returns:
        matplotlib figure
    """
    if colors is None:
        colors = ["#3B82F6", "#10B981", "#F59E0B", "#EF4444"]
    
    fig, ax = plt.subplots(figsize=(6, 3.5), dpi=75)
    fig.patch.set_facecolor('white')
    
    ax.bar(categories, values, color=colors[:len(categories)])
    ax.set_title(title, fontsize=12, fontweight="bold", color="#1F2937")
    ax.set_ylabel(ylabel, color="#6B7280")
    ax.grid(axis="y", alpha=0.3)
    ax.set_facecolor("#FAFAFA")
    
    plt.tight_layout()
    return fig


def create_pie_chart(labels, values, title="Pie Chart", colors=None):
    """
    Create a pie chart
    
    Args:
        labels: List of label names
        values: List of values for each label
        title: Chart title
        colors: List of colors for pie slices (optional)
    
    Returns:
        matplotlib figure
    """
    if colors is None:
        colors = ["#10B981", "#F59E0B", "#3B82F6", "#EF4444"]
    
    fig, ax = plt.subplots(figsize=(6, 3.5), dpi=75)
    fig.patch.set_facecolor('white')
    
    ax.pie(values, labels=labels, autopct="%1.0f%%", colors=colors[:len(labels)], startangle=90)
    ax.set_title(title, fontsize=12, fontweight="bold", color="#1F2937")
    
    plt.tight_layout()
    return fig


def create_line_chart(x_values, y_values, title="Line Chart", xlabel="X-Axis", ylabel="Y-Axis", color="#3B82F6"):
    """
    Create a line chart
    
    Args:
        x_values: List of X-axis values
        y_values: List of Y-axis values
        title: Chart title
        xlabel: X-axis label
        ylabel: Y-axis label
        color: Line color
    
    Returns:
        matplotlib figure
    """
    fig, ax = plt.subplots(figsize=(6, 3.5), dpi=75)
    fig.patch.set_facecolor('white')
    
    ax.plot(x_values, y_values, color=color, marker='o', linewidth=2, markersize=6)
    ax.set_title(title, fontsize=12, fontweight="bold", color="#1F2937")
    ax.set_xlabel(xlabel, color="#6B7280")
    ax.set_ylabel(ylabel, color="#6B7280")
    ax.grid(alpha=0.3)
    ax.set_facecolor("#FAFAFA")
    
    plt.tight_layout()
    return fig


def create_dashboard_charts(categories, sales, statuses, status_counts):
    """
    Create dashboard with bar and pie charts
    
    Args:
        categories: List of product categories
        sales: List of sales values
        statuses: List of status labels
        status_counts: List of status counts
    
    Returns:
        matplotlib figure with 2 subplots
    """
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(12, 3.5), dpi=75)
    fig.patch.set_facecolor('white')

    # Bar chart - Sales by Category
    colors = ["#3B82F6", "#10B981", "#F59E0B", "#EF4444"]
    ax1.bar(categories, sales, color=colors[:len(categories)])
    ax1.set_title("Total Sales by Product", fontsize=12, fontweight="bold", color="#1F2937")
    ax1.set_ylabel("Amount ($)", color="#6B7280")
    ax1.grid(axis="y", alpha=0.3)
    ax1.set_facecolor("#FAFAFA")

    # Pie chart - Inventory Status
    pie_colors = ["#10B981", "#F59E0B"]
    ax2.pie(status_counts, labels=statuses, autopct="%1.0f%%", colors=pie_colors[:len(statuses)], startangle=90)
    ax2.set_title("Inventory Status", fontsize=12, fontweight="bold", color="#1F2937")

    plt.tight_layout()
    
    return fig
