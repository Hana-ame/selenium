import winreg
import requests
import zipfile

# reg = winreg.ConnectRegistry(None, winreg.HKEY_CURRENT_USER)
key = winreg.OpenKeyEx(winreg.HKEY_CURRENT_USER,r'SOFTWARE\Microsoft\Edge\BLBeacon')
user_data_dir, _ = winreg.QueryValueEx(key, "version")
print(user_data_dir)
           
url = rf'https://msedgedriver.microsoft.com/{user_data_dir}/edgedriver_win64.zip'
print(url)

local_filename = "edgedriver_win64.zip"
# 设置 stream=True 启用流式传输
with requests.get(url, stream=True) as response:
    response.raise_for_status()  # 确保请求成功
    with open(local_filename, 'wb') as f:
        # 分块读取并写入，chunk_size 可自定义（例如 8192 bytes）
        for chunk in response.iter_content(chunk_size=8192):
            if chunk:  # 过滤掉保持连接的空白块
                f.write(chunk)

zipfile.ZipFile(r"./edgedriver_win64.zip").extractall(r'edgedriver_win64')