# Pandas Analyzer & Data Visualization Project
# Required libraries: pandas, numpy, matplotlib, seaborn

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

class SalesDataAnalyzer:
    def __init__(self):
        self.data = pd.DataFrame()

    def __del__(self):
        print("SalesDataAnalyzer object closed.")

    def load_data(self, file_path):
        try:
            self.data = pd.read_csv(file_path)
            print("Dataset loaded successfully!")
        except FileNotFoundError:
            print("CSV file not found. Check the file path.")
        except Exception as e:
            print("Error while loading file:", e)

    # Display basic information about the dataset
    def explore_data(self):
        if self.data.empty:
            print("Please load a dataset first.")
            return

        print("\nFirst 5 rows:")
        print(self.data.head())

        print("\nLast 5 rows:")
        print(self.data.tail())

        print("\nColumn names:")
        print(self.data.columns)

        print("\nData types:")
        print(self.data.dtypes)

        print("\nDataset information:")
        self.data.info()

        print("\nDescriptive information:")
        print(self.data.describe())

    # Handle missing values
    def clean_data(self):
        if self.data.empty:
            print("Please load a dataset first.")
            return

        print("\nMissing values:")
        print(self.data.isnull().sum())

        # Fill missing  with column mean .... data faching sode usin CHATGPT
        for column in self.data.select_dtypes(include=np.number).columns:
            self.data[column] = self.data[column].fillna(self.data[column].mean())

        # Fill missing text values with the word Unknown
        for column in self.data.select_dtypes(include="object").columns:
            self.data[column] = self.data[column].fillna("Unknown")

        print("\nMissing values handled.")
        print(self.data.isnull().sum())

    # Perform mathematical operations and NumPy array operations
    def mathematical_operations(self):
        if self.data.empty:
            print("Please load a dataset first.")
            return

        print("\nSales and Profit columns:")
        print(self.data[["Sales", "Profit"]])

        # Convert DataFrame columns into NumPy arrays
        sales_array = self.data["Sales"].to_numpy()
        profit_array = self.data["Profit"].to_numpy()

        print("\nSales NumPy array:")
        print(sales_array)

        # Array indexing and slicing
        print("\nFirst sales value:", sales_array[0])
        print("First five sales values:", sales_array[0:5])

        # Element-wise mathematical operations
        print("\nSales + Profit:")
        print(sales_array + profit_array)

        print("\nSales - Profit:")
        print(sales_array - profit_array)

        print("\nSales * 2:")
        print(sales_array * 2)

        # Combine two arrays
        combined_array = np.concatenate((sales_array, profit_array))
        print("\nCombined array:")
        print(combined_array)

        # Split an array into two parts
        split_array = np.array_split(sales_array, 2)
        print("\nSplit sales array:")
        print(split_array)

    # Combine this DataFrame with another DataFrame
    def combine_data(self, other_data):
        if self.data.empty:
            print("Please load a dataset first.")
            return

        combined = pd.concat([self.data, other_data], ignore_index=True)
        print("\nCombined DataFrame:")
        print(combined)

    # Split DataFrame by region
    def split_data(self):
        if self.data.empty:
            print("Please load a dataset first.")
            return

        for region, group in self.data.groupby("Region"):
            print("\nRegion:", region)
            print(group)

    # Search, sort and filter data
    def search_sort_filter(self):
        if self.data.empty:
            print("Please load a dataset first.")
            return

        product = input("Enter product name to search: ")
        print("\nSearch result:")
        print(self.data[self.data["Product"].str.contains(product, case=False, na=False)])

        print("\nData sorted by Sales:")
        print(self.data.sort_values(by="Sales", ascending=False))

        region = input("\nEnter region to filter: ")
        print("\nFiltered data:")
        print(self.data[self.data["Region"].str.contains(region, case=False, na=False)])

    # aggregate functions
    def aggregate_functions(self):
        if self.data.empty:
            print("Please load a dataset first.")
            return

        print("\nTotal Sales:", self.data["Sales"].sum())
        print("Average Sales:", self.data["Sales"].mean())
        print("Maximum Sales:", self.data["Sales"].max())
        print("Minimum Sales:", self.data["Sales"].min())
        print("Number of records:", self.data["Sales"].count())

        print("\nRegion-wise total sales:")
        print(self.data.groupby("Region")["Sales"].sum())

    # Calculate statistical values
    def statistical_analysis(self):
        if self.data.empty:
            print("Please load a dataset first.")
            return

        print("\nStandard Deviation:")
        print(self.data[["Sales", "Profit"]].std())

        print("\nVariance:")
        print(self.data[["Sales", "Profit"]].var())

        print("\n25%, 50% and 75% Percentiles:")
        print(self.data[["Sales", "Profit"]].quantile([0.25, 0.50, 0.75]))

        print("\nOther statistical information:")
        print(self.data[["Sales", "Profit"]].describe())

    # Create a pivot table
    def create_pivot_table(self):
        if self.data.empty:
            print("Please load a dataset first.")
            return

        table = pd.pivot_table(
            self.data,
            values="Sales",
            index="Region",
            columns="Product",
            aggfunc="sum",
            fill_value=0
        )
        print("\nSales Pivot Table:")
        print(table)

    # Create graphs using Matplotlib and Seaborn
    def visualize_data(self):
        if self.data.empty:
            print("Please load a dataset first.")
            return

        print("\n1. Bar Plot")
        print("2. Line Plot")
        print("3. Scatter Plot")
        print("4. Pie Chart")
        print("5. Histogram")
        print("6. Stack Plot")
        print("7. Seaborn Heatmap")
        print("8. Seaborn Box Plot")

        choice = input("Enter graph choice: ")

        if choice == "1":
            # Bar graph
            self.data.groupby("Product")["Sales"].sum().plot(kind="bar")
            plt.title("Product-wise Sales")
            plt.xlabel("Product")
            plt.ylabel("Sales")

        elif choice == "2":
            # Line graph using plt.plot()
            plt.plot(self.data["Date"], self.data["Sales"], marker="o")
            plt.title("Sales Trend")
            plt.xlabel("Date")
            plt.ylabel("Sales")
            plt.xticks(rotation=45)

        elif choice == "3":
            # Scatter graph
            plt.scatter(self.data["Sales"], self.data["Profit"])
            plt.title("Sales and Profit")
            plt.xlabel("Sales")
            plt.ylabel("Profit")

        elif choice == "4":
            # Pie chart
            product_sales = self.data.groupby("Product")["Sales"].sum()
            plt.pie(product_sales, labels=product_sales.index, autopct="%1.1f%%")
            plt.title("Product-wise Sales Share")

        elif choice == "5":
            # Histogram
            plt.hist(self.data["Sales"], bins=5, edgecolor="black")
            plt.title("Sales Distribution")
            plt.xlabel("Sales")
            plt.ylabel("Frequency")

        elif choice == "6":
            # Stack plot
            region_sales = self.data.groupby("Region")["Sales"].sum()
            plt.stackplot(
                range(len(region_sales)),
                region_sales.values,
                labels=region_sales.index
            )
            plt.title("Region-wise Sales Stack Plot")
            plt.xlabel("Region Number")
            plt.ylabel("Sales")
            plt.legend()

        elif choice == "7":
            # Seaborn heatmap
            numeric_data = self.data[["Sales", "Profit", "Year"]]
            sns.heatmap(numeric_data.corr(), annot=True, cmap="Blues")
            plt.title("Sales Data Heatmap")

        elif choice == "8":
            # Seaborn box plot
            sns.boxplot(x="Product", y="Sales", data=self.data)
            plt.title("Product-wise Sales Box Plot")
            plt.xticks(rotation=30)

        else:
            print("Invalid graph choice.")
            return

        plt.tight_layout()
        plt.show()

    # Save the current graph as an image
    def save_visualization(self):
        file_name = input("Enter image file name (example: sales_graph.png): ")
        plt.savefig(file_name)
        print("Graph saved successfully as", file_name)


# Main program
analyzer = SalesDataAnalyzer()

while True:
    print("\n========== SALES DATA ANALYZER ==========")
    print("1. Load Dataset")
    print("2. Explore Data")
    print("3. Mathematical and Array Operations")
    print("4. Handle Missing Data")
    print("5. Aggregate Functions")
    print("6. Statistical Analysis")
    print("7. Search, Sort and Filter")
    print("8. Combine DataFrames")
    print("9. Split DataFrame")
    print("10. Create Pivot Table")
    print("11. Data Visualization")
    print("12. Save Visualization")
    print("13. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        file_path = input("Enter CSV file path (or sales_data.csv): ")
        analyzer.load_data(file_path)

    elif choice == "2":
        analyzer.explore_data()

    elif choice == "3":
        analyzer.mathematical_operations()

    elif choice == "4":
        analyzer.clean_data()

    elif choice == "5":
        analyzer.aggregate_functions()

    elif choice == "6":
        analyzer.statistical_analysis()

    elif choice == "7":
        analyzer.search_sort_filter()

    elif choice == "8":
        if analyzer.data.empty:
            print("Please load a dataset first.")
        else:
            # Create a small second DataFrame for combining
            other_data = pd.DataFrame({
                "Date": ["2026-05-01"],
                "Product": ["Tablet"],
                "Region": ["North"],
                "Sales": [30000],
                "Profit": [4000],
                "Year": [2026]
            })
            analyzer.combine_data(other_data)

    elif choice == "9":
        analyzer.split_data()

    elif choice == "10":
        analyzer.create_pivot_table()

    elif choice == "11":
        analyzer.visualize_data()

    elif choice == "12":
        analyzer.save_visualization()

    elif choice == "13":
        print("Exiting the program. Goodbye!")
        break

    else:
        print("Invalid choice. Please try again.")
