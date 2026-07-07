import csv
newFile = open("C://Users//Admin//Desktop//Data//insurance_company.txt",
               "w",
               encoding='utf-8')
with open(
    "C://Users//Admin//Desktop//data//insurance_company//"
    "d7d90c7c-aacc-424b-9801-ec7805fe0116.csv",
    encoding='utf-8'
) as r_file:
    file_reader = list(csv.reader(r_file))[2:]
    for row in file_reader:
        newDateTime = ''
        if (row[5] != ''):
            dateTimeList = row[5].split(" ")
            dateList = dateTimeList[0].split("-")
            dateList.reverse()
            timeList = dateTimeList[1].split(":")
            timeList[2] = timeList[2].split(".")[0]
            newDateTime = ", ".join(dateList) + ', ' + ", ".join(timeList)
        newFile.write('{{active: {0}, address: {1}, commentary: {2}, create_date: {3}, email: {4}, \
index: {5}, item_code: {6}, item_name: {7}, phone_number: {8}, siebel_id: {9}, uuid4: {10}\n'.format(row[1],
                                                                                                                             '"' + row[3] + '"' if row[3] != '' else "null",
                                                                                                                             '"' + row[4] + '"' if row[4] != '' else "null",
                                                                                                                             "TIME(" + newDateTime + ")" if row[5] != '' else "udm:(NOW())",
                                                                                                                             '"' + row[7] + '"' if row[7] != '' else "null",
                                                                                                                             '"' + row[8] + '"' if row[8] != '' else "null",
                                                                                                                             '"' + row[9] + '"' if row[9] != '' else "null",
                                                                                                                             '"' + row[10] + '"' if row[10] != '' else "null",
                                                                                                                             '"' + row[11] + '"' if row[11] != '' else "null",
                                                                                                                             '"' + row[13] + '"' if row[13] != '' else "null",
                                                                                                                             '"' + row[14] + '"' if row[14] != '' else "null"
                                                                                                                             #22, 03, 2023 if row[4] != '' else "null",
                                                                                                                             #'udm:(inquiry_common:inquiry_result_type_classifier:' + row[3] + ')' if row[3] != '' else "null",
                                                                                                                             #'udm:(inquiry_common:inquiry_type_classifier:' + row[2] + ')' if row[2] != '' else "null"                                                                               
                                                                                                                                         ))
newFile.close()
