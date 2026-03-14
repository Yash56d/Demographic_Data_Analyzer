import pandas as pd


def calculate_demographic_data(print_data=True):
    # Read dataset
    df = pd.read_csv("adult.data.csv")

    # 1. Number of people of each race
    race_count = df["race"].value_counts()

    # 2. Average age of men
    average_age_men = round(df[df["sex"] == "Male"]["age"].mean(), 1)

    # 3. Percentage of people with Bachelor's degree
    total_people = len(df)
    bachelors_count = len(df[df["education"] == "Bachelors"])
    percentage_bachelors = round((bachelors_count / total_people) * 100, 1)

    # 4. Percentage with advanced education earning >50K
    advanced_education = ["Bachelors", "Masters", "Doctorate"]
    higher_education = df[df["education"].isin(advanced_education)]
    lower_education = df[~df["education"].isin(advanced_education)]

    higher_education_rich = round(
        (len(higher_education[higher_education["salary"] == ">50K"]) /
         len(higher_education)) * 100, 1
    )

    # 5. Percentage without advanced education earning >50K
    lower_education_rich = round(
        (len(lower_education[lower_education["salary"] == ">50K"]) /
         len(lower_education)) * 100, 1
    )

    # 6. Minimum work hours per week
    min_work_hours = df["hours-per-week"].min()

    # 7. Percentage of those working minimum hours earning >50K
    min_workers = df[df["hours-per-week"] == min_work_hours]
    rich_min_workers = round(
        (len(min_workers[min_workers["salary"] == ">50K"]) /
         len(min_workers)) * 100, 1
    )

    # 8. Country with highest percentage earning >50K
    country_counts = df["native-country"].value_counts()
    country_rich_counts = df[df["salary"] == ">50K"]["native-country"].value_counts()

    highest_earning_country_percentage = (
        (country_rich_counts / country_counts) * 100
    ).dropna()

    highest_earning_country = highest_earning_country_percentage.idxmax()
    highest_earning_country_percentage = round(
        highest_earning_country_percentage.max(), 1
    )

    # 9. Most popular occupation for those earning >50K in India
    india_rich = df[(df["native-country"] == "India") & (df["salary"] == ">50K")]
    top_IN_occupation = india_rich["occupation"].value_counts().idxmax()

    if print_data:
        print("Number of each race:\n", race_count)
        print("Average age of men:", average_age_men)
        print("Percentage with Bachelors degrees:", percentage_bachelors)
        print("Percentage with higher education that earn >50K:", higher_education_rich)
        print("Percentage without higher education that earn >50K:", lower_education_rich)
        print("Min work time:", min_work_hours)
        print("Percentage of rich among those who work fewest hours:", rich_min_workers)
        print("Country with highest percentage of rich:", highest_earning_country)
        print("Highest percentage of rich people in country:", highest_earning_country_percentage)
        print("Top occupations in India for those earning >50K:", top_IN_occupation)

    return {
        "race_count": race_count,
        "average_age_men": average_age_men,
        "percentage_bachelors": percentage_bachelors,
        "higher_education_rich": higher_education_rich,
        "lower_education_rich": lower_education_rich,
        "min_work_hours": min_work_hours,
        "rich_percentage": rich_min_workers,
        "highest_earning_country": highest_earning_country,
        "highest_earning_country_percentage": highest_earning_country_percentage,
        "top_IN_occupation": top_IN_occupation,
    }