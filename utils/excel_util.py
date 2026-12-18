import openpyxl


def clean(val):
    if isinstance(val, str):
        # 把不间断空格 \xa0 替换成普通空格，再去掉首尾空格
        return val.replace("\xa0", " ").strip()
    return val


def read_excel(file_path):
    wb = openpyxl.load_workbook(file_path, data_only=True)
    sheet = wb.active
    rows = list(sheet.iter_rows(values_only=True))

    # 表头也清洗一遍
    headers = [clean(h) for h in rows[0]]
    data_list = []

    for row in rows[1:]:
        if any(row):
            item = {}
            for i in range(len(headers)):
                item[headers[i]] = clean(row[i]) if row[i] is not None else ""
            data_list.append(item)

    return data_list
