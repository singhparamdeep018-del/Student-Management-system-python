def management():
    print('WELCOME TO THE PROGRAM OF STUDENT_MANAGEMENT')
    print('MENU\n 1.Add Data or Create New Marksheet \n 2.View Previous Records Report \n 3.Exit' )
    opt=input('Enter ( 1 or 2 or 3  ) :')
    if opt == '1':

      import time                          
      print('Setting Up Enviroment .', end= "")
      for i in range (5) :
        time.sleep(0.5)
        print('.' , end = '' , flush = True)
      print('\nEnviroment Setup Done')
      session = input('Enter Session :')
      course = input('Enter Class :')
      sub = int(input('How Many Subjects are there in course :'))
      exam = input('Enter Exam Type : \n 1.MST-1 \n 2.MST-2 \n 3.Final Exam ')
      subject = []
      maxx_di = {}
      student ={}
      for i in range(sub) :
            subj = input(f'''Enter subject {i+1} :''')
            subject.append(subj)
      for i in subject:
            maxmarks = input(f'Enter Maximum Marks of {i} :')
            maxmarks = int(maxmarks)
            maxx_di[i]=maxmarks          # the subject wise max marks are being assigned here .
      tms = sum(maxx_di.values())        # to do sum of all the values existing in a dictionary .
      current_students = []
      while True :
            stu = input('Enter Student Name :')
            current_students.append(stu)
            marks = {}
            for subje in subject :
                mark = int(input(f"Enter Marks of {subje} :"))
                marks[subje]=mark
            total = sum(marks.values())
            percentage = int((total / tms )* 100)
            if percentage> 95 :
                grade = 'O'
            elif  percentage>= 90 :
                grade = 'A+'
            elif  percentage>= 85 :
                grade = 'A'
            elif percentage>=80 :
                grade = 'B+'
            elif percentage>= 75 :
                grade = 'B'
            elif percentage >= 70 :
                grade = 'C+'
            elif 70 > percentage :
                grade = 'Reappear'
            
            if  percentage> 40 :
                result = 'PASS'

            student[stu]={
              'Marks': marks,
              'Total': total,
              'Sub_Total': maxx_di[i],
              'Maximum': tms,
              'Percentage': percentage ,
              'Result': result,
              'Grade': grade,
              'Exam': exam,
              'Session': session,
              'Course': course
            }
            print('Do you want to add another student ? (Yes or No )')
            check = input('ENTER :')
            check = check.upper()
            if check =='NO' :
              break
            elif check =='YES':
              continue
    
      import time 
      print('Sending Data to Server', end= "")
      for i in range (5) :
        time.sleep(0.5)
        print('.' , end = '' , flush = True)
      print('\nSuccussfully Sent to server .')    
      import time 
      print('Recieving Output', end= "")
      for i in range (7) :
        time.sleep(0.7)
        print('.' , end = '' , flush = True)
      print('\nRecieved')

      import sqlite3 
      conn = sqlite3.connect('student.db')
      cur = conn.cursor()
      cur.execute(""" 
        CREATE TABLE IF NOT EXISTS Students (
            Name TEXT , 
            Subject TEXT,
            Sub_Total INTEGER ,
            Marks INTEGER ,
            Exam  TEXT ,
            Session TEXT,
            Course TEXT,
            Result TEXT ,
            Grade TEXT ,
            Percentage INTEGER ,
            Total INTEGER ,
            Maximum_Marks INTEGER
            )
            """)
      for stu_name , data in student.items():

        marks = data['Marks']
        total = data['Total']
        tms = data['Maximum']
        percentage = data['Percentage']
        result = data['Result']
        grade = data['Grade']
        exam = data['Exam']
        session = data['Session']
        course = data["Course"]
        for subject , mark in marks.items():
          sub_total = maxx_di[subject]
          cur.execute("""
        INSERT INTO Students 
        (
        Name,
        Subject,
        Sub_total,
        Marks,
        Exam,
        Session,
        Course,
        Result,
        Grade,
        Percentage,
        Total,
        Maximum_Marks
        )
        VALUES
       (?,?,?,?,?,?,?,?,?,?,?,?)
        """,
        (
            stu_name,
            subject,
            sub_total,
            mark,
            exam,
            session,
            course,
            result,
            grade,
            percentage,
            total,
            tms
        ))
        conn.commit()
      import time 
      print('Updating Data.', end= "")
      for i in range (7) :
        time.sleep(0.5)
        print('.' , end = '' , flush = True)
      print('\nData Updated')
      print('DO YOU WANT TO GENERATE THE MARKSHEET ? (YES OR NO )')
      a = input('ENTER:')
      a = a.upper()
      if a =='YES':
        from reportlab.platypus import (SimpleDocTemplate , Table , TableStyle ,Paragraph ,Spacer , Image)
        from reportlab.lib.styles import getSampleStyleSheet
        from reportlab.lib import colors
        from reportlab.lib.units import inch
        from reportlab.lib.pagesizes import A4
        from reportlab.lib.enums import (TA_CENTER,TA_JUSTIFY,TA_LEFT,TA_RIGHT)
        cur.execute('SELECT * FROM Students')
        rows = cur.fetchall()
        for name in current_students :
        
         cur.execute("""
         SELECT *
         FROM Students
         WHERE Name = ?""" ,(name,))
        rows = cur.fetchall()
    
        pdf = SimpleDocTemplate(f"{name}.pdf",
        pagesize = A4,
        leftMargin = 20, 
        rightMargin = 20,
        topMargin = 20 ,
        bottomMargin = 20 
        )
        styles = getSampleStyleSheet()
        elements = []
        logo = Image('MOCO.jpg')
        logo.drawWidth = 1.8*inch
        logo.drawHeight = 1.8*inch
        elements.append(logo)
        heading = Paragraph(
          '<b>MOCO THE PRIVATE UNIVERSITY</b>',
         styles['Title']
         )
        elements.append(heading)
        elements.append(Spacer(1,10))
        student_info = [
          ['NAME',rows[0][0]],
          ['COURSE',rows[0][6]],
          ['SESSION',rows[0][5]],
          ['EXAM',rows[0][4]],
          ['RESULTS',rows[0][7]],
          ['GRADE',rows[0][8]],
          ['PERCENTAGE',f'{rows[0][9]}%'],
          ['TOTAL',f'{rows[0][10]}/{rows[0][11]}']
        ]
        heading2 = Paragraph(
          '<b>STUDENT DETAILS </b>',
         styles['Title']
        )
        
        elements.append(heading2)
        info_table = Table(
            student_info,
            colWidths=[180,320])
        info_table.setStyle(TableStyle([
          ('GRID',(0,0),(-1,-1),1,
        colors.black),
          ('BACKGROUND',(0,0),(0,-1),
        colors.lightgrey)
        ]))
        elements.append(info_table)


        elements.append(Spacer(1,20))

        styles['Heading3'].alignment = TA_LEFT
        styles['Heading3'].fontSize = 16 
        h = Paragraph(
            """<b> MARKS PER SUBJECT DETAILS </b>""",
            styles['Heading3']
        )
        
        elements.append(h)

        elements.append(Spacer(1,10))
        
        subject_table = [
          ['Subject','Marks']
        ]
        for row in rows :
          subject_table.append(
            [
                row[1],
                f'{row[3]}/{row[2]}'
            ]
            )
        table = Table(
            subject_table,
            colWidths=[250 ,250]
        )
        table.setStyle(TableStyle([
          ('BACKGROUND',(0,0),(-1,0),
        colors.lightgrey),
          ('TEXTCOLOR',(0,0),(-1,0),
        colors.black),
          ('FONTNAME' ,(0,0),(-1,-1),
        'Helvetica-Bold'),
          ('FONTSIZE',(0,0),(-1,-1) , 12),
          ('BOTOMPADDING',(0,0),(-1,0),10),
          ('GRID',(0,0),(-1,-1),1,
        colors.black),
          ('ALIGN',(0,0),(-1,-1),'CENTER'),
          ('VALIGN',(0,0),(-1,-1),'MIDDLE'),
          ('BACKGROUND',(0,0),(-1,0),
        colors.beige)
        ]))
        elements.append(table)
        elements.append(Spacer(1,25))

        styles['Heading2'].alignment = TA_RIGHT
        footer = Paragraph(
          '<b>Controller of Examination</b>',
          styles['Heading2']
        )
        elements.append(Spacer(1,5))
        elements.append(footer)
        styles['Heading4'].alignment = TA_LEFT
        instruction = Paragraph(
            "<b>IMPORTANT INSTRUCTIONS</b>",
            styles['Heading3']
        )
        elements.append(instruction)
        inst2 = Paragraph(
            """1.This is a E-DMC solely for the project Work . <br/> 
            2.This document is not a valid document to be used in judiciary system .<br/>
            3.All rights of the text , information , logo etc. used in this document is reserved by there respective Authorities .""",
            styles['BodyText']
        )
        elements.append(inst2)
        pdf.build(elements)
        import time 
        print('Creating Pdf.', end= "")
        for i in range (5) :
          time.sleep(0.5)
          print('.' , end = '' , flush = True)
        print('\nPdf Created.')
      elif a== 'NO' :
         print('Data Added Successfully ')
         print('Thanks for Using us .')
    elif opt == '2':
       import time 
       print('Syncing Data.',end ='')
       for i in range(5):
          time.sleep(0.5)
          print('.' , end = '' , flush = True)
       print('\nData Synced Successfully.')
       print('WHICH COURSE LIST DO YOU WANT WITH MARKS OF EACH STUDENT ?')
       cour = input('Enter :')

       import sqlite3
       conn = sqlite3.connect('student.db')
       cur = conn.cursor()
       cur.execute("""
       SELECT Name , Subject , Marks , Total ,Maximum_Marks, Grade , Sub_Total FROM Students WHERE 
       Course = ? ORDER BY Name """,(cour,))
       rows = cur.fetchall()
       Sync = {}
       for Name , Subject , Marks , Total , Maximum_Marks, Grade , sub_total in rows:
          if Name not in Sync :
             Sync[Name]={}
          Sync[Name][Subject]=Marks
          Sync[Name]['Total']=Total
          Sync[Name]['Total Marks']=Maximum_Marks
          Sync[Name]['Subject Total']=sub_total
          Sync[Name]['Grade']=Grade
       from reportlab.platypus import (SimpleDocTemplate , Table , TableStyle ,Paragraph ,Spacer , Image)
       from reportlab.lib.styles import getSampleStyleSheet
       from reportlab.lib import colors
       from reportlab.lib.units import inch
       from reportlab.lib.pagesizes import A4
       from reportlab.lib.enums import (TA_CENTER,TA_JUSTIFY,TA_LEFT,TA_RIGHT)
       
    
       pdf = SimpleDocTemplate(f"{cour}_Course_Report.pdf",
        pagesize = A4,
        leftMargin = 20, 
        rightMargin = 20,
        topMargin = 20 ,
        bottomMargin = 20 
        )
       styles = getSampleStyleSheet()
       elements = []
       logo = Image('MOCO.jpg')
       logo.drawWidth = 1.8*inch
       logo.drawHeight = 1.8*inch
       elements.append(logo)
       heading = Paragraph(
          '<b>MOCO THE PRIVATE UNIVERSITY </b>',
         styles['Title']
         )
       elements.append(heading)
       elements.append(Spacer(1,10))
       student_info = [
          ['COURSE',cour],
          ['Total Students',len(Sync)]
        ]
       heading2 = Paragraph(
          '<b>CUMMULATIVE RESULT SHEET</b>',
         styles['Title']
        )
        
       elements.append(heading2)
       info_table = Table(
            student_info,
            colWidths=[180,320])
       info_table.setStyle(TableStyle([
          ('GRID',(0,0),(-1,-1),1,
        colors.black),
          ('BACKGROUND',(0,0),(0,-1),
        colors.lightgrey)
        ]))
       elements.append(info_table)


       elements.append(Spacer(1,20))

       styles['Heading3'].alignment = TA_LEFT
       styles['Heading3'].fontSize = 16 
       h = Paragraph(
            """<b> MARKS WITH GRADES   </b>""",
            styles['Heading3']
        )
        
       elements.append(h)

       elements.append(Spacer(1,10))
       cur.execute("""SELECT DISTINCT Subject FROM Students WHERE Course = ? ORDER BY Subject""",(cour,))
       subjects = [row[0] for row in cur.fetchall()]
        
       table_data =[
          ['Name']+subjects+['Total ','Grade']
       ]
       for name , data in Sync.items():
          row = [name]
          for subject in subjects :
            row.append(data.get(subject,('-')))
          row.append(data.get('Total','-'))
          row.append(data.get('Grade','-'))
          table_data.append(row)
          table = Table(table_data)
          table.setStyle(TableStyle([
          ('BACKGROUND',(0,0),(-1,0),
          colors.lightgrey),
          ('TEXTCOLOR',(0,0),(-1,0),
          colors.black),
          ('FONTNAME' ,(0,0),(-1,0),
         'Helvetica-Bold'),
          ('FONTSIZE',(0,0),(-1,-1) , 12),
          ('BOTOMPADDING',(0,0),(-1,0),10),
          ('GRID',(0,0),(-1,-1),1,
          colors.black),
          ('ALIGN',(0,0),(-1,-1),'CENTER'),
          ('VALIGN',(0,0),(-1,-1),'MIDDLE'),
          ('BACKGROUND',(0,0),(-1,-1),
          colors.beige)
          ]))
       elements.append(table)
       elements.append(Spacer(1,10))

       styles['Heading2'].alignment = TA_RIGHT
       footer = Paragraph(
          '<b>Controller of Examination</b>',
          styles['Heading2']
        )
       elements.append(Spacer(1,5))
       elements.append(footer)
       styles['Heading4'].alignment = TA_LEFT
       instruction = Paragraph(
            "<b>IMPORTANT INSTRUCTIONS</b>",
            styles['Heading3']
        )
       elements.append(instruction)
       inst2 = Paragraph(
            """1.This is a E-DMC solely for the project Work . <br/> 
            2.This document is not a valid document to be used in judiciary system .<br/>
            3.All rights of the text , information , logo etc. used in this document is reserved by there respective Authorities .""",
            styles['BodyText']
        )
       elements.append(inst2)
       pdf.build(elements)
       import time 
       print('Creating Pdf.', end= "")
       for i in range (5) :
          time.sleep(0.5)
          print('.' , end = '' , flush = True)
       print('\nPdf Created.')
    elif opt == '3':
       print('Thanks for Using US , BYY ')
       print('Function Ended ')
if __name__ == '__main__':
   management()


       
       
    
    

    


              
        
    
        

      
         

         

    


