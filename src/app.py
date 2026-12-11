from sqlalchemy import create_engine, Column , INTEGER, String, Float
from sqlalchemy.orm import declarative_base, session, sessionmaker 

engin = create_engine("sqlite:///Movies_IMDB.db", echo=False)
engin.connect()

Base = declarative_base()

class movie_info(Base):
    __tablename__ = "movie_info"
    id = Column(INTEGER, primary_key = True)
    title = Column(String, nullable=False)
    country = Column(String)
    rate = Column(Float)

class actor_info(Base):
    __tablename__ = "actor_info"
    id = Column(INTEGER, primary_key = True)
    fullname = Column(String, nullable= False)
    age = Column(INTEGER)
    awards = Column(String)

#==================================================
Base.metadata.create_all(engin)
#================================================
st = sessionmaker(bind= engin)
sessionLocal = st()

#add
obj = movie_info(title = "inception", country = "usa", rate= 9.3)
obj_1 = movie_info(title = "Outlander", country = "Scotland", rate= 8.7)

#sessioLocal.add_all([obj, obj_1])
#sessioLocal.commit()
#=======================================================
obj_2 = actor_info(fullname = "Jim Carry", age = 43, awards = "3 oscars" )
#sessioLocal.add(obj_2)
#sessioLocal.commit()
#=============================================================
#serch
#movie_obj = sessionLocal.query(movie_info).filter_by(title= "inception").first()#&all
# print(movie_obj.title)
# print(movie_obj.country)
# print(movie_obj.rate)
movie_obj_2 = sessionLocal.query(movie_info).filter_by(country= "usa", title = "inception").all()
# for item in movie_obj_2:
#     print(item.title)
#     print(item.country)
#     print(item.rate)
#========================================
#serch
#movie_obj = sessionLocal.query(movie_info).filter(movie_info.rate > 5.0).all()
# for item in movie_obj:
#      print(item.title)
#      print(item.country)
#      print(item.rate)
#like (phone)

#update
# movie_obj = sessionLocal.query(movie_info).filter_by(title = "inception").first()
# if movie_obj != None:
#     movie_obj.rate = 8.0
#     movie_obj.country = "IRI"
#     sessionLocal.commit()

#delete
movie_obj = sessionLocal.query(movie_info).filter_by(title = "inception").first()
if movie_obj != None:
    sessionLocal.delete(movie_obj)
    sessionLocal.commit()
