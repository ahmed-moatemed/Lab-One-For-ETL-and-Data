import glob
import pandas as pd 
import xml.etree.ElementTree as ET 
from datetime import datetime 

log_file = "log_file.txt"
target_file = "transformed_data.csv"

def extract_from_csv(file):

  dataframe = pd.read_csv(file)

  return dataframe

def extract_from_json(file):

  dataframe = pd.read_json(file, lines = True)

  return dataframe

def extract_from_xml(file):

  dataframe = pd.DataFrame(columns = ["car_model", "year_of_manufacture", "price", "fuel"])

  tree = ET.parse(file)
  root = tree.getroot()

  for car in root:
    car_model = car.find("car_model").text
    year_of_manufacture = int(car.find("year_of_manufacture").text)
    price = float(car.find("price").text)
    fuel = car.find("fuel").text 
    dataframe = pd.concat([dataframe, pd.DataFrame([{
      "car_model": car_model, 
      "year_of_manufacture": year_of_manufacture, 
      "price": price, 
      "fuel": fuel}])], ignore_index= True)

  return dataframe

def extract():
  extracted_data = pd.DataFrame(columns = ["car_model", "year_of_manufacture", "price", "fuel"])

  for csvFile in glob.glob("*.csv"):
    if csvFile != target_file:
      extracted_data = pd.concat([extracted_data, pd.DataFrame(extract_from_csv(csvFile))], ignore_index= True)

  for jsonFile in glob.glob("*.json"):
    extracted_data = pd.concat([extracted_data, pd.DataFrame(extract_from_json(jsonFile))], ignore_index= True)

  for xmlFile in glob.glob("*.xml"):
    extracted_data = pd.concat([extracted_data, pd.DataFrame(extract_from_xml(xmlFile))], ignore_index= True)

  return extracted_data

def transform(data):

  data['price'] = round(data['price'], 2)

  return data

def load_data(target_file, data):

  data.to_csv(target_file)

def log_progress(message): 
    timestamp_format = '%Y-%h-%d-%H:%M:%S' 
    now = datetime.now() 
    timestamp = now.strftime(timestamp_format) 
    with open(log_file,"a") as f: 
        f.write(timestamp + ',' + message + '\n') 


log_progress("ETL Will Start")

log_progress("Extract Will Start")

extracted_data = extract()

log_progress("Extract Ended")

log_progress("Transform Will Start")

transformed_data = transform(extracted_data)

log_progress("Transform Ended")

log_progress("Load Will Start")

load_data(target_file,transformed_data)

log_progress("Load Ended")


log_progress("ETL Ended")
