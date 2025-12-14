import sqlite3
from flask import Flask, redirect, url_for, session, request, render_template
from random import shuffle
import os
def index():
    session['vic_id']=1
    session['tec_id']=-1
    session['tehnar']=1
    if request.method=="GET":
        conn=sqlite3.connect('db_scripts.sqlite')
        cursor=conn.cursor()
        cursor.execute('''SELECT * FROM quiz''')
        res_after=cursor.fetchall()
        print(res_after)
        session['bad_uns']=list()
        return  render_template('victorina.html', name1=res_after)

    if request.method=="POST":
        session["vic_id"]=request.form.get('list_victorin')
        
        return redirect(url_for('test'))





def test():
    if session['tec_id']==-1:
        session['test_result']=get_question_after()
        print(session['test_result'])
        shuffle(session['test_result'])
    if request.method=="GET":
        session["chet"]=0    
    if request.method=="POST":
        if session['true_unswer']==request.form.get('name1'):
            session["chet"]+=1
        

        else:
            print(session['test_result'][session['tec_id']])
            session['bad_uns'].append((session['test_result'][session['tec_id']][0], session['true_unswer'], request.form.get('name1')))
            
    session['tec_id']+=1
    
    
    
    if session['tec_id']>=len(session['test_result']):
        
        return redirect(url_for('result'))
    
    else:
        corteg=session['test_result'][session['tec_id']]
        spisok=list(corteg[1:])
        session['true_unswer']=spisok[0]
        shuffle(spisok)
        return render_template('test.html', corteg=corteg[0], listic=spisok)
    
def result():
    print(session['bad_uns'])
    return render_template('result.html', chet=session["chet"], bad_uns=session['bad_uns'], len=len)




def get_question_after():
    if session['tehnar']==1:
        conn=sqlite3.connect('db_scripts.sqlite')
    else:
        conn=sqlite3.connect('db_polzovately.sqlite')
    cursor=conn.cursor()
    cursor.execute('''SELECT question.question, question.answer, 
    question.wrong1, question.wrong2, question.wrong3 
    FROM quiz_content, question WHERE quiz_content.question_id=question.id 
    AND quiz_content.quiz_id=(?)''', [session['vic_id']])
    res_after=cursor.fetchall()

    return res_after


def aftor():
    if request.method=='POST':
        session['listoc']=list()
        session['a']=request.form.get('name_vic')
        session['listoc'].append(session['a'])
        conn=sqlite3.connect('db_polzovately.sqlite')
        cursor=conn.cursor()
        cursor.execute('''SELECT * FROM quiz''')
        names=cursor.fetchall()
        session['number_names']=len(names)+1
        #cursor.execute('''INSERT INTO quiz(name) VALUES(?)''', [a])
        conn.commit()
        cursor.close()
        print(session['a'])
        print(session['listoc'])


        conn=sqlite3.connect('db_polzovately.sqlite')
        cursor=conn.cursor()
        cursor.execute('''INSERT INTO quiz(name, name_polz) VALUES(?, ?)''', [session['listoc'][0], session['number_user']])
        cursor.close()
        conn.commit()

        
        #return render_template('create_vic.html')
        return redirect(url_for('vop'))
    else:
        #return redirect(url_for('vop'))
        return render_template('create_vic.html')


def vop():
    if request.method=='POST':
        print('hellow')
        conn=sqlite3.connect('db_polzovately.sqlite')
        cursor=conn.cursor()
        cursor.execute('''SELECT * FROM question''')
        quest=cursor.fetchall()
        session['number_quest']=len(quest)+1
        conn.commit()
        cursor.close()

        if len(session['listoc'])>1:
            session['listoc'].clear()
            session['listoc'].append(session['a'])


        b=request.form.get('vop')
        session['listoc'].append(b)


        c=request.form.get('true_an')
        session['listoc'].append(c)


        d=request.form.get('an2')
        session['listoc'].append(d)


        e=request.form.get('an3')
        session['listoc'].append(e)


        f=request.form.get('an4')
        session['listoc'].append(f)
        print(session['listoc'])
        
        conn=sqlite3.connect('db_polzovately.sqlite')
        cursor=conn.cursor()
        cursor.execute('''INSERT INTO question(question, answer, wrong1, wrong2, wrong3) VALUES(?, ?, ?, ?, ?)''', [session['listoc'][1], session['listoc'][2], session['listoc'][3], session['listoc'][4], session['listoc'][5]])

        cursor.execute('''INSERT INTO quiz_content(quiz_id, question_id) VALUES(?, ?)''', [session['number_names'], session['number_quest']])
        cursor.close()
        conn.commit()
        return redirect(url_for('vop'))


    else:
        return render_template('vopros_p.html')




def watching():
    session['vic_id']=1
    session['tec_id']=-1
    session['tehnar']=0
    if request.method=="GET":
        conn=sqlite3.connect('db_polzovately.sqlite')
        cursor=conn.cursor()
        cursor.execute('''SELECT * FROM quiz''')
        res_after=cursor.fetchall()
        return render_template('gl2.html', name1=res_after)
    else:
        after=request.form.get('vvod')
        print(after)
        if after!=None:
            conn=sqlite3.connect('db_polzovately.sqlite')
            cursor=conn.cursor()
            cursor.execute('''SELECT quiz.id, quiz.name, quiz.name_polz  FROM quiz, user WHERE user.name=(?) AND user.id=quiz.name_polz''', [after])
            res_after=cursor.fetchall()
            

            return render_template('gl2.html', name1=res_after)
        session["vic_id"]=request.form.get('list_polsovatel')
        return redirect(url_for('test'))

        
papka=os.getcwd()
app=Flask(__name__, template_folder=papka, static_folder=papka)


def getting():
    if request.method=='POST':
        names=request.form.get('name')
        conn=sqlite3.connect('db_polzovately.sqlite')
        cursor=conn.cursor()
        print(names)
        cursor.execute('''INSERT INTO user(name) VALUES(?)''', [names])
        
        cursor=conn.cursor()
        cursor.execute('''SELECT * FROM user''')
        user_id=cursor.fetchall()
        session['number_user']=len(user_id)
        conn.commit()
        cursor.close()
        return redirect(url_for('aftor'))
    else:
        return render_template('names.html')


if __name__ == '__main__':
    app.config['SECRET_KEY']='Fhxwsv35jzxvs'
    app.add_url_rule('/', 'index', index, methods=["POST", "GET"])
    app.add_url_rule('/test', 'test', test, methods=["POST", "GET"])
    app.add_url_rule('/result', 'result', result, methods=["POST", "GET"])
    app.add_url_rule('/vic_cr', 'aftor', aftor, methods=["POST", "GET"])
    app.add_url_rule('/vop_cv', 'vop', vop, methods=["POST", "GET"])
    app.add_url_rule('/gl2', 'watching', watching, methods=["POST", "GET"])
    app.add_url_rule('/get_name', 'getting', getting, methods=["POST", "GET"])
    app.run()
#host=('0.0.0.0')
