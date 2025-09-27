function getmeme(){
    fetch('/meme')
        .then(response => response.json())
        .then(data => {
            document.getElementById("meme-title").textContent = "Title: " + data.title;
            document.getElementById("meme-image").src = data.image;
            document.getElementById("meme-author").textContent = "This Post was Published by u/" + data.author;
        })

}

setInterval(getmeme, 60000);