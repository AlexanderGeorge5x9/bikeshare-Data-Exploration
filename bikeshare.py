import time
import pandas as pd
import numpy as np

CITY_DATA = {
    'chicago': 'chicago.csv',
    'new york city': 'new_york_city.csv',
    'washington': 'washington.csv'
}
VALID_MONTHS = ['all', 'january', 'february', 'march', 'april', 'may', 'june']
VALID_DAYS = ['all', 'sunday', 'monday', 'tuesday', 'wednesday', 'thursday', 'friday', 'saturday']


def get_filters():
    """Asks user to specify a city, month, and day to analyze."""
    print("Hello! Let's explore some US bikeshare data!")

    while True:
        city = input("Please enter the required city (chicago, new york city, washington):\n").strip().lower()
        if city in CITY_DATA:
            break
        print("That's not a valid city! Please choose chicago, new york city, or washington.")

    while True:
        month = input("Please enter the required month (all, january, february, ..., june):\n").strip().lower()
        if month in VALID_MONTHS:
            break
        print("That's not a valid month! Please enter 'all' or a month from january to june.")

    while True:
        day = input("Please enter the required day (all, monday, tuesday, ..., sunday):\n").strip().lower()
        if day in VALID_DAYS:
            break
        print("That's not a valid day! Please enter 'all' or a day of the week.")

    print('-' * 40)
    return city, month, day


def load_data(city, month, day):
    """Loads data for the specified city and filters by month and day if applicable."""
    df = pd.read_csv(CITY_DATA[city.lower()])
    df['Start Time'] = pd.to_datetime(df['Start Time'])

    df['month'] = df['Start Time'].dt.month
    df['day_of_week'] = df['Start Time'].dt.day_name()

    if month.lower() != 'all':
        months = ['january', 'february', 'march', 'april', 'may', 'june']
        month_num = months.index(month.lower()) + 1
        df = df[df['month'] == month_num]

    if day.lower() != 'all':
        df = df[df['day_of_week'] == day.title()]

    return df


def time_stats(df):
    """Displays statistics on the most frequent times of travel."""
    print('\nCalculating The Most Frequent Times of Travel...\n')
    start_time = time.time()

    popular_month = df['Start Time'].dt.month_name().mode().iloc[0]
    print('Most Frequent Start Month:', popular_month)

    popular_day = df['day_of_week'].mode().iloc[0]
    print('Most Frequent Day of Week:', popular_day)

    popular_hour = df['Start Time'].dt.hour.mode().iloc[0]
    print('Most Frequent Start Hour:', popular_hour)

    print(f"\nThis took {time.time() - start_time:.4f} seconds.")
    print('-' * 40)


def station_stats(df):
    """Displays statistics on the most popular stations and trip."""
    print('\nCalculating The Most Popular Stations and Trip...\n')
    start_time = time.time()

    print('Most Frequent Start Station:', df['Start Station'].mode().iloc[0])
    print('Most Frequent End Station:', df['End Station'].mode().iloc[0])

    route = df['Start Station'] + " -> " + df['End Station']
    print('Most Frequent Trip Route:', route.mode().iloc[0])

    print(f"\nThis took {time.time() - start_time:.4f} seconds.")
    print('-' * 40)


def trip_duration_stats(df):
    """Displays statistics on the total and average trip duration."""
    print('\nCalculating Trip Duration...\n')
    start_time = time.time()

    total_sec = df['Trip Duration'].sum()
    mean_sec = df['Trip Duration'].mean()
    print(f"Total Travel Time: {total_sec:,.0f} seconds ({total_sec / 3600:,.1f} hours)")
    print(f"Average Travel Time: {mean_sec:,.1f} seconds ({mean_sec / 60:,.1f} minutes)")

    print(f"\nThis took {time.time() - start_time:.4f} seconds.")
    print('-' * 40)


def user_stats(df):
    """Displays statistics on bikeshare users."""
    print('\nCalculating User Stats...\n')
    start_time = time.time()

    print("User Types:\n", df['User Type'].value_counts())

    if 'Gender' in df.columns:
        print("\nGender Counts:\n", df['Gender'].value_counts())

    if 'Birth Year' in df.columns:
        valid_years = df['Birth Year'].dropna()
        print('\nEarliest Birth Year:', int(valid_years.min()))
        print('Most Recent Birth Year:', int(valid_years.max()))
        print('Most Common Birth Year:', int(valid_years.mode().iloc[0]))

    print(f"\nThis took {time.time() - start_time:.4f} seconds.")
    print('-' * 40)


def main():
    while True:
        city, month, day = get_filters()
        df = load_data(city, month, day)

        time_stats(df)
        station_stats(df)
        trip_duration_stats(df)
        user_stats(df)

        i = 0
        while i < len(df):
            raw = input('\nWould you like to see 5 rows from the data table? Enter yes or no.\n').strip().lower()
            if raw == 'yes':
                print(df.iloc[i:i + 5])
                i += 5
            else:
                break

        restart = input('\nWould you like to restart? Enter yes or no.\n').strip().lower()
        if restart != 'yes':
            break


if __name__ == "__main__":
    main()
