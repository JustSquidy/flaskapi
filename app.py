from flask import Flask, render_template, request  # NOT the same as requests 
from github_api import get_github_user

app = Flask(__name__)

@app.route('/')
def homepage():
    return render_template('index.html')

@app.route('/get_user')
def get_user_info(): #gets user information from the api and displayes it on the page
    print('form data is:', request.args) #requests args is a dictionary 
    username = request.args.get('username') # more safe but returns none if user not found
    user_info, error_message = get_github_user(username)
    # username = request.args.get('username') # more common but can throw error if user not found
    if error_message:
        return render_template('error.html', error_message=error_message)
    else:
        return render_template('github.html', user_info=user_info)


if __name__ == '__main__':
    app.run()