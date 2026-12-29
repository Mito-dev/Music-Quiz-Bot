DELETE FROM songs
WHERE track_name IN (
    SELECT track_name
    FROM songs
    GROUP BY track_name
    HAVING COUNT(DISTINCT album_name) > 1
);


# ada beberapa lagu yang namanya sama tapi albumnya beda, jadi Micho hapus lagu yang albumnya beda, biar ga ada lagu duplikat di quiznya nanti.