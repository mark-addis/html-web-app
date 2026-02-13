from lib.album import Album
'''
Test instantiation
'''
def test_album_constructor():
    album = Album(2, 'Test Title', 1984, 1)
    assert album.id == 2
    assert album.title == 'Test Title'
    assert album.release_year == 1984
    assert album.artist_id == 1

def test_album_equality():
    album_1 = Album(2, 'Test Title', 1984, 1)
    album_2 = Album(2, 'Test Title', 1984, 1)
    assert album_1 == album_2