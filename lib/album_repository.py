from lib.album import Album
from lib.artist import Artist
class AlbumRepository:
    def __init__(self, connection):
        self.db_connection = connection


    def all(self):
        rows = self.db_connection.execute('SELECT * FROM albums')
        albums = []
        for row in rows:
            album = Album(row['id'], row['title'], row['release_year'], row['artist_id'])
            albums.append(album)
        return albums
    
    def create(self, album):
        rows = self.db_connection.execute(
            'INSERT INTO albums (title, release_year, artist_id) VALUES (%s, %s, %s) RETURNING id',
            [album.title, album.release_year, album.artist_id]
        )
        album.id = rows[0]['id']
        return None
    
    def find(self, id):
        rows = self.db_connection.execute('SELECT * FROM albums WHERE id = %s', [id])
        row = rows[0]
        return Album(row['id'], row['title'], row['release_year'], row['artist_id'])
    
    def find_artist_by_album(self, album_id):
        rows = self.db_connection.execute(
            'SELECT * FROM artists JOIN albums on artists.id = albums.artist_id WHERE albums.id = %s', [album_id]
        )
        albums = []
        if len(rows) == 0:
            return ''
        for row in rows:
            album = Album(row['id'], row['title'], row['release_year'], row['artist_id'])
            albums.append(album)
        artist = Artist(rows[0]['artist_id'], rows[0]['name'], rows[0]['genre'])
        return artist
    
    def find_albums_by_artist(self, artist_id):
        rows = self.db_connection.execute(
        'SELECT albums.*, artists.name, artists.genre FROM albums JOIN artists ON artists.id = albums.artist_id WHERE artists.id = %s', 
        [artist_id]
        )
        print("============== Rows:", rows)
    
        if len(rows) == 0:
            return None
    
        albums = []
        for row in rows:
            album = Album(row['id'], row['title'], row['release_year'], row['artist_id'])
            albums.append(album)
    
        artist = Artist(rows[0]['artist_id'], rows[0]['name'], rows[0]['genre'])
    
        return albums
    