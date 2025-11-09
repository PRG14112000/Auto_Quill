const record = document.querySelector(".record")

record.onclick = ()=>{
		console.log("Recorder Clicked");
		window.open("http://localhost:8080/recorder/","_blank");
}
