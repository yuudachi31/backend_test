# python -m 會告訴 Python 直接執行其安裝目錄下的 pipenv 模組，保證能找到它。
# python -m pipenv install  初始化才需要用 會新增Pipfile，Pipfile.lock
# python -m pipenv shell 進入虛擬環境
## pip freeze 查看安裝套件
## cat Pipfile 觀察安裝的套件 
# 在已經開啟pipenv shell 的情況 直接 pip install (套件) 
# python -m pipenv install requests flask 安裝套件 如這裡是安裝 requests 和 flask
# python -m pipenv run python app.py	在虛擬環境中執行 app.py 腳本
# exit 退出環境
# python -m pipenv install fastapi uvicorn
# python -m pipenv run pip freeze



### Pipfile.lock檔案，⽤來記錄相依套件的hash
### 兩個#是指在虛擬環境中