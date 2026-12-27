from mysql import connector

class BookManagement():
    def __init__(self):
        self.connection=connector.connect(
            user="root",
            password="Sre859028#",
            database="bookstore",
            host="localhost"  
        )
        print("connection is successfull........")
        
      
    def post(self,**kwargs):
        try:
            self.cursor=self.connection.cursor()
            query="""insert into books(book_id,title,author,category,price,stock)
            values(%s,%s,%s,%s,%s,%s)"""
            value=[i for i in kwargs.values()]
                
            self.cursor.execute(query,value)
            self.connection.commit()
            print("data inserted succesfully..........")
            
        except Exception as e:
            print(e)
        
      
    def get(self):
        try:
            self.cursor=self.connection.cursor()
            query="select * from books"
            self.cursor.execute(query)
            data=self.cursor.fetchall()
            for i in data:
                print(i)
        except Exception as e:
            print(e)
            
    def get_data(self,keyid):
        try:
            self.cursor=self.connection.cursor()
            query="select * from books where book_id=%s"
            values=(keyid,)
            self.cursor.execute(query,values)
            data=self.cursor.fetchone()
            return(data)
        except Exception as e:
            print(e)
            
      
    def retrieve(self,ID):
        try:
            records=self.get_data(keyid=ID)
            if records!=None:
                query="select * from books where book_id=%s"
                values=(ID,)
                self.cursor.execute(query,values)
                data=self.cursor.fetchone()
                print(data)
            else:
                print("Record not found...............")
        except Exception as e:
            print(e)    
     
     
    def delete(self,ID):
        try:
            records=self.get_data(keyid=ID)
            if records!=None:
                query="delete from books where book_id=%s"
                values=(ID,)
                self.cursor.execute(query,values)
                self.connection.commit()
                print("Record deleted successfully...............")
            else:
                print("record not found.........")
     
        except Exception as e:
            print(e)
        
            
    def update(self,ID,**kwargs):
        try:
            records=self.get_data(keyid=ID)
            if records!=None:
                placeholder=""
                for i in kwargs.keys():
                    placeholder+=i +"=%s, "
                    
                placeholder=placeholder.rstrip(", ")
                
                query=f"update books {placeholder} where id =%s"
                
                values=list(kwargs.values())   
                values.append("book_id")
                
                self.cursor.execute(query,values)
                
                self.connection.commit()
                print("Record updated successfully.........")
                
            else:
                print("Record not found..........")
        except Exception as e:
            print(e)  
        
    def cost_retrieve(self,ID):
            try:
                records=self.get_data(keyid=ID)
                if records!=None:
                    query="select * from books where price >500"
                    values=(ID,)
                    self.cursor.execute(query,values)
                    data=self.cursor.fetchone()
                    print(data)
                else:
                    print("Record not found...............")
            except Exception as e:
                print(e)    
           
obj1=BookManagement()


while True:
    print("1.TO INSERT RECORD")
    print("2.TO RETRIEVE ALL RECORDS")
    print("3.TO RETRIEVE RECORD USING ID")
    print("4.TO DELETE A RECORD")
    print("5.TO UPDATE RECORD")
    print("6.TO RETREVE BASED ON COST")
    print("7.EXIT")
    
    
    cho=int(input("Enter your choice::"))
    
    if cho==1:
        obj1.post(book_id=114,title="Animal Kingdom",author="Henry cavill",category="documentry",price=550,stock=10)
    elif cho==2:
        obj1.get()
    elif cho==3:
        obj1.retrieve()
    elif cho==4:
        obj1.delete()
    elif cho==5:
        obj1.update(ID=111,title="NaturePower",author="OMV kurup",category="Story",price=499,stock=15)
    elif cho==6:
        obj1.cost_retrieve()
    elif cho==7:
        print("EXIT..........")
        break
        
        
        
    connector.close()
        
    
    
# obj1.post(book_id=114,title="Animal Kingdom",author="Henry cavill",category="documentry",price=550,stock=10)
obj1.get()
# obj1.retrieve(ID=55)

# obj1.delete(ID=113)
# obj1.update(ID=111,title="NaturePower",author="OMV kurup",category="Story",price=499,stock=15)
obj1.cost_retrieve(114)