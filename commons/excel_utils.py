import pandas
def read_excel_to_list(excel_path,sheet_name):
    # 1. 读取 Excel 文件
    data = pandas.read_excel(excel_path,sheet_name=sheet_name,engine='openpyxl')
    # 2. 把表格数据 转成 [{}, {}, {}] 格式
    dict_list = data.to_dict(orient='records')
    return dict_list

# if __name__== '__main__':
#     read_excel_to_list(r"D:\pycharm\ui-auto\ui-auto\data.xlsx","Sheet1")