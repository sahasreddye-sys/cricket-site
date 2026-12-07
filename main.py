from pyscript import document, when, window  # type: ignore  # only exists in the browser


def number(box_id):
    return float(document.querySelector(box_id).value)


@when("change", "#video-file")
def open_video(event):
    files = event.target.files
    if files.length == 0:
        return
    # a temporary address for the local file, nothing is uploaded
    url = window.URL.createObjectURL(files.item(0))
    document.querySelector("#player").src = url


@when("click", "#calculate")
def calculate(event):
    result = document.querySelector("#result")
    try:
        frames = number("#arrival") - number("#release")
        fps = number("#fps")
        distance = number("#distance")
    except ValueError:
        result.textContent = "Fill in every box."
        return

    if frames <= 0 or fps <= 0:
        result.textContent = "Arrival must be after release, and fps above 0."
        return

    kmh = distance / (frames / fps) * 3.6
    result.textContent = f"{kmh:.1f} km/h"


document.querySelector("#calculate").disabled = False
document.querySelector("#result").textContent = "Ready."
