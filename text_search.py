import re
import sys
import os

inputFilename = sys.argv[1]
outputFileName = sys.argv[2]
argList = sys.argv[3:]
inputFilePath = os.path.join(os.getcwd() , inputFilename)
outputFilePath = os.path.join(os.getcwd() , outputFileName)

#extracting string to search and patterns to match
_strings = []
_patterns = []
[_strings.append(arg) if not "p:" in arg else _patterns.append(arg) for arg in argList]
print("Search Strings: ",_strings)
print("Search Patterns: ",_patterns)

#going to search
with open(outputFilePath, mode="w") as output_file:
    with open(inputFilePath, mode="r") as input_file:
        for line in input_file:
            for item in argList:
                if "p:" in item:
                    _pattern = "".join(list(item)[2:])
                    if len(re.findall(f"{_pattern}", str(line))) != 0:
                        output_file.write(line)
                        print(line)
                        break
                else:
                    if item in line:
                        output_file.write(line)
                        print(line)
                        break
