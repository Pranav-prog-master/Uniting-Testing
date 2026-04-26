import json, unittest, datetime, calendar

# Load the three JSON files
with open("./data-1.json","r", encoding="utf-8") as f:
    jsonData1 = json.load(f)
with open("./data-2.json","r", encoding="utf-8") as f:
    jsonData2 = json.load(f)
with open("./data-result.json","r", encoding="utf-8") as f:
    jsonExpectedResult = json.load(f)

# Convert json data from format 1 to the expected format
def convertFromFormat1(jsonObject):
    locationParts = jsonObject["location"].split("/")
    return {
        'deviceID': jsonObject['deviceID'],
        'deviceType': jsonObject['deviceType'],
        'timestamp': jsonObject['timestamp'],  
        'location': {
            'country': locationParts[0],
            'city': locationParts[1],
            'area': locationParts[2],
            'factory': locationParts[3],
            'section': locationParts[4]
        },
        'data': {
            'status': jsonObject['operationStatus'],
            'temperature': jsonObject['temp']
        }
    }

# Convert ISO 8601 date string (UTC) to milliseconds since Unix epoch
# Steps: parse string -> get UTC seconds via timegm -> multiply by 1000 -> add ms from microseconds
def isoToMilliseconds(isoString):
    dt = datetime.datetime.strptime(isoString, "%Y-%m-%dT%H:%M:%S.%fZ")
    return calendar.timegm(dt.timetuple()) * 1000 + dt.microsecond // 1000

# Convert json data from format 2 to the expected format
def convertFromFormat2(jsonObject):
    timestamp = isoToMilliseconds(jsonObject['timestamp'])

    return {
        'deviceID': jsonObject['device']['id'],
        'deviceType': jsonObject['device']['type'],
        'timestamp': timestamp,
        'location': {
            'country': jsonObject['country'],
            'city': jsonObject['city'],
            'area': jsonObject['area'],
            'factory': jsonObject['factory'],
            'section': jsonObject['section']
        },
        'data': {
            'status': jsonObject['data']['status'],
            'temperature': jsonObject['data']['temperature']
        }
    }

def main(jsonObject):
    if jsonObject.get('device') is None:
        return convertFromFormat1(jsonObject)
    else:
        return convertFromFormat2(jsonObject)

# Unit tests
class TestSolution(unittest.TestCase):
    def test_sanity(self):
        result = json.loads(json.dumps(jsonExpectedResult))
        self.assertEqual(result, jsonExpectedResult)

    def test_dataType1(self):
        result = main(jsonData1)
        self.assertEqual(result, jsonExpectedResult, 'Converting from Type 1 failed')

    def test_dataType2(self):
        result = main(jsonData2)
        self.assertEqual(result, jsonExpectedResult, 'Converting from Type 2 failed')

if __name__ == '__main__':
    unittest.main()
