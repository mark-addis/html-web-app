import os
from flask import Flask, request, render_template, redirect
from lib.database_connection import get_flask_database_connection
from lib.album import Album
from lib.album_repository import AlbumRepository
from lib.artist import Artist
from lib.artist_repository import ArtistRepository

# Create a new Flask app
app = Flask(__name__)

# == Your Routes Here ==

@app.route('/goodbye')
def get_goodbye():
    return render_template('goodbye.html', goodbye='Bye!')

@app.route('/albums')
def get_albums():
    connection = get_flask_database_connection(app)
    repository = AlbumRepository(connection)
    albums = repository.all()
    return render_template('albums/index.html', albums=albums)

@app.route('/albums', methods=['POST'])
def create_album():
    connection = get_flask_database_connection(app)
    repository = AlbumRepository(connection)

    title = request.form['title']
    release_year = int(request.form['release_year'])
    album = Album(None, title, release_year, 1)
    repository.create(album)
    return redirect(f'/albums')

@app.route('/albums/new')
def get_new_album():
    return render_template('albums/new.html')

@app.route('/artists/new')
def get_new_artist():
    return render_template('artists/new.html')

# GET /books/<id>
# # Returns a single book
@app.route('/albums/<int:id>', methods=['GET'])
def get_album(id):
    connection = get_flask_database_connection(app)
    repository = AlbumRepository(connection)
    artist = repository.find_artist_by_album(id)
    album = repository.find(id)
    return render_template('albums/album.html', album=album, artist=artist)

@app.route('/artists')
def get_artists():
    connection = get_flask_database_connection(app)
    repository = ArtistRepository(connection)
    artists = repository.all()
    #return "\n".join(f'{artist}' for artist in results)
    return render_template('albums/artists.html', artists=artists)

'''
@app.route('/artist/<int:id>', methods=['GET'])
def get_artist(id):
    connection = get_flask_database_connection(app)
    repository = ArtistRepository(connection)
    artist = repository.find(id)
    return render_template('albums/artist.html', artist=artist)
'''

@app.route('/artists', methods=['POST'])
def post_artist():
    connection = get_flask_database_connection(app)
    respository = ArtistRepository(connection)
    artist = Artist(None, request.form['name'], request.form['genre'])
    respository.create(artist)
    return redirect(f'/artists') 

@app.route('/artist/<int:id>', methods=['GET'])
def get_artist_album(id):
    connection = get_flask_database_connection(app)
    respository = ArtistRepository(connection)
    album_repo = AlbumRepository(connection)
    artist = respository.find(id)
    albums = album_repo.find_albums_by_artist(artist.id)
    return render_template('albums/list.html', artist=artist, albums=albums)

# == Example Code Below ==

# GET /emoji
# Returns a smiley face in HTML
# Try it:
#   ; open http://localhost:5001/emoji
@app.route('/emoji', methods=['GET'])
def get_emoji():
    # We use `render_template` to send the user the file `emoji.html`
    # But first, it gets processed to look for placeholders like {{ emoji }}
    # These placeholders are replaced with the values we pass in as arguments
    return render_template('emoji.html', emoji=':)')

# This imports some more example routes for you to see how they work
# You can delete these lines if you don't need them.
from example_routes import apply_example_routes
apply_example_routes(app)

# == End Example Code ==

# These lines start the server if you run this file directly
# They also start the server configured to use the test database
# if started in test mode.
if __name__ == '__main__':
    app.run(debug=True, port=int(os.environ.get('PORT', 5001)))
