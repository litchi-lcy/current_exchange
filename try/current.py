from flask import Flask, render_template, request
import requests

app = Flask(__name__)

# 使用 exchangerate.host 的API密钥
EXCHANGE_API_KEY = '621f952c9475ec72623497c0ecc3da29'

@app.route('/', methods=['GET', 'POST'])
def index():
    result = None
    error = None
    
    if request.method == 'POST':
        try:
            amount = float(request.form['amount'])
            from_cur = request.form['from_cur'].upper()
            to_cur = request.form['to_cur'].upper()
            
            # 使用正确的API端点
            url = f"http://api.exchangerate.host/convert"
            params = {
                'access_key': EXCHANGE_API_KEY,
                'from': from_cur,
                'to': to_cur,
                'amount': amount
            }
            
            response = requests.get(url, params=params)
            data = response.json()
            
            print("API返回的JSON内容：", data)
            
            # 检查API是否成功响应
            if data.get('success', False):
                result = f"{amount} {from_cur} = {data['result']:.2f} {to_cur}"
            else:
                # 提取错误信息
                error_info = data.get('error', {}).get('info', '未知错误')
                error = f"API错误: {error_info}"
                
        except ValueError:
            error = "请输入有效的金额"
        except KeyError:
            error = "API响应格式错误，缺少必要字段"
        except Exception as e:
            error = f"处理请求时出错: {str(e)}"
    
    return render_template('index.html', result=result, error=error)

if __name__ == '__main__':
    app.run(debug=True)