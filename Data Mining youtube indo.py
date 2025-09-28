import pandas as pd 
import re 
from googleapiclient. discovery import build 
import matplotlib.pyplot as mpl
from Sastrawi.Stemmer.StemmerFactory import StemmerFactory 

Factory = StemmerFactory()
stemmer = Factory.create_stemmer()

API_KEY = 'AIzaSyCd2YRpKDnCc88QtSZn9PCjXLzlgK2X84o'
Video_Id = 'e5awqOObmqo'

youtube = build('youtube', 'v3', developerKey= API_KEY)

comments = []
nextPageToken = None

while True:
    request = youtube.commentThreads().list(
        part= "snippet",
        videoId = Video_Id,
        maxResults = 50,
        pageToken = nextPageToken
    )
    response = request.execute()

    for item in response["items"]:
        comment = item["snippet"]["topLevelComment"]["snippet"]
        comments.append({
            "author": comment["authorDisplayName"],
            "text": comment["textDisplay"],
            "likes": comment["likeCount"],
            "published_at": comment["publishedAt"]
        })
    
        nextPageToken = response.get("nextPageToken")
    if not nextPageToken:
        break


df = pd.DataFrame(comments)


positif = ["bagus", "hebat", "keren", "mantap", "suka", "terbaik", "luar biasa"]
negatif = ["jelek", "buruk", "parah", "benci", "jelek", "ngaco", "payah"]

#
def cleanText(text):
    text = text.lower()
    text = re.sub(r'hhtp\S+' , '', text)
    text = re.sub(r'[^a-zA-Z\s]', '', text)
    return text


def analisis_sentimen(text):
    teks = cleanText(text)
    skor = 0
    for kata in teks.split():
        if kata in positif:
            skor += 1
        elif kata in negatif:
            skor -= 1
        

        if skor > 0:
            return "Positif"
        elif skor < 0:
            return "Negatif"
        else:
            return "Netral"
        


df["sentiment"] = df["text"].apply(analisis_sentimen)

sentimenCount = df["sentiment"].value_counts()

print(sentimenCount)
