import csv
newFile = open(
    "C://Users//Admin//Desktop//Data//process_attribute_diagramNew.txt",
    "w",
    encoding='utf-8')

with open(
    "C://Users//Admin//Desktop//data//process_attribute_diagram//"
    "a9119188-680e-4a93-945a-2185d83c605b.csv",
    encoding='utf-8'
) as r_file:
    file_reader = list(csv.reader(r_file))[2:]

    for row in file_reader:
        uuidCode = ''
        prAttrCode = []

        with open(
            "C://Users//Admin//Desktop//data//process_attribute_diagram//"
            "465fbece-e9e2-46d7-9b03-9830b00f4339.csv",
            encoding='utf-8'
        ) as r_file_uuid4:
            fileReaderUUID = list(csv.reader(r_file_uuid4))[2:]

            for uuidRow in fileReaderUUID:
                if (uuidRow[0] == row[1]):
                    uuidCode = uuidRow[1]

        with open(
            "C://Users//Admin//Desktop//data//process_attribute_diagram//"
            "cce6ff79-84c4-4a25-bcaf-44dc2f5cd355.csv",
            encoding='utf-8'
        ) as r_file_pr_attr:
            fileReaderrPrAttr = list(csv.reader(r_file_pr_attr))[2:]
            for prAttrRow in fileReaderrPrAttr:
                if (prAttrRow[0] == row[2]):
                    prAttrCode = [prAttrRow[1], prAttrRow[2]]
        newFile.write('id:{3}{{diagram: udm:(diagram_editor:diagram:by_uuid4(\'{0}\')[0]), process_attribute: udm:(diagram_editor:process_attribute:by_code_and_data_type(diagram_editor:process_attribute_classifier:{1}, diagram_editor:data_type_classifier:{2})[0])}},\n'.format(uuidCode,
                                                                                               prAttrCode[1],
                                                                                               prAttrCode[0],
                                                                                               row[1]
                                                                                               ))
newFile.close()
