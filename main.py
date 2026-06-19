# with open("weather_data.csv") as data_file:
#     data = data_file.readlines()
#     print(data)
# import csv
#
# temperature = []
# with open("weather_data.csv") as data_file:
#     data = csv.reader(data_file)
#
#     for row in data:
#         temperature.append(row[1])
# temperature.pop(0)
# temp = [int(item) for item in temperature]
#
# print(temp)
# A whole DataFrame is 2D (like a table with rows and columns)
# A Series is 1D (like a single column or a list)
import pandas
from dask.array import average

data = pandas.read_csv("weather_data.csv")
temp_list = data["temp"].to_list()
m = data["temp"].mean()
maximum = data["temp"].max()

# print(maximum)
# print(data.condition)

#printing the row with max value of the temperate
# print(data[data.temp == maximum])
temp = data[data.day == "Monday"].temp
#or
t = data[data.day == "Monday"]
temperature_monday = t.temp[0]
# f_temp = (temp * 9/5) + 32
print(temperature_monday)
f_temp = (temperature_monday * 9/5) + 32
print(f_temp)