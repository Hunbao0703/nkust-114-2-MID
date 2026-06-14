async function reloadEarthquake() {
    document.getElementById('earthquakecontent').innerText = "loading....";

    const response = await fetch('/api/earthquake');
    const data = await response.json();

    document.getElementById('earthquakeimg').src = data.img_url;
    document.getElementById('earthquakeuptime').innerText = `uptime:${data.uptime}`;
    document.getElementById('earthquakecontent').innerHTML = `
        <p style="font-size: 30px; margin-top: 0px;">${data.report}</p>
        <p>地震編號: ${data.No} | ${data.time}(UTC + 8)</p>
        <p>芮氏規模: ${data.value}</p>
        <p>深度: ${data.depth} 公里</p>
        <p>位置: ${data.location}</p>
        <p>北緯: ${data.location_Latitude}度</p>
        <p>東經: ${data.location_Longitude}度</p>
        <div class="area_value" id="area_value" style="font-size: 30px;">各地最大震度</div>

    `;
    for (const a of data.area_value) {
        document.getElementById('area_value').innerHTML += `
            <hr style="
            border:none;
            height:1px;
            background:rgba(255,255,255,.15);
            margin:15px 0;
            ">
            <p style="font-size: 24px;">${a[0]}</p>
            <p>${a[1]}</p>
        `;
    }
}

async function reloadTemp() {
    document.getElementById('tempcontent').innerHTML =`loading....`;

    const response = await fetch('/api/temp');
    const data = await response.json();

    document.getElementById('temp_title').innerText = `中央氣象署【${data.event}特報】`
    document.getElementById('tempuptime').innerText = `uptime:${data.uptime}`;
    document.getElementById('tempcontent').innerHTML = `
        <p>${data.time} 發布<p>
        <p>${data.description}<p>
        <p>${data.instruction} 發布<p>
        <div id="area_temp" style="font-size: 30px;">${data.event}區域</div>    
    `;
    var area = "";
    for (const a of data.area) area += a + " ";
    document.getElementById('area_temp').innerHTML += `<p>${area}</p>`;
    
}

async function reloadRain() {
    document.getElementById('raincontent').innerHTML =`loading....`;

    const response = await fetch('/api/rain');
    const data = await response.json();

    document.getElementById('rain_title').innerText = `中央氣象署【${data.type}】`
    document.getElementById('rainuptime').innerText = `uptime:${data.uptime}`;
    document.getElementById('raincontent').innerHTML = `
        <p>${data.time} 發布<p>
        <p>${data.description}<p>  
    `;
    
}

async function reloadWeather() {
    const response = await fetch('/api/weather');
    const data = await response.json();
    document.getElementById('weatheruptime').innerText = `uptime:${data.uptime}`;

    for (let i = 0;i < data.location.length;i += 3) {
        document.getElementById("weathers").innerHTML = "";
        for (let x = 0;x < 3;x++) {
            document.getElementById("weathers").innerHTML += `
                <div class="weather" id="weather">
                <h2 style="border-bottom: 1px solid black; margin-top: 0px;">${data.location[i + x]}</h2>
                <p>${data.time[i + x][0]}</p>
                <p>${data.wx[i + x][0]}</p>
                <p>最低溫 ${data.min_temp[i + x][0]}</p>
                <p>最高溫 ${data.max_temp[i + x][0]}</p>
                <p>${data.descripiton[i + x][0]}</p>
                <p>-</p>
                <p>${data.time[i + x][1]}</p>
                <p>${data.wx[i + x][1]}</p>
                <p>最低溫 ${data.min_temp[i + x][1]}</p>
                <p>最高溫 ${data.max_temp[i + x][1]}</p>
                <p>${data.descripiton[i + x][1]}</p>
                </div>
            `;
        }
        await sleep(3000);
    }
}

async function sleep(duration) {
    return new Promise((resolve) => setTimeout(resolve, duration));
}




setInterval(reloadEarthquake, 60000);
setInterval(reloadRain, 60000);
setInterval(reloadTemp, 60000);
setInterval(reloadWeather, 3600000);