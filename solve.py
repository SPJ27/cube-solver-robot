import kociemba

faces = {
    "U": "YYBYYRYYR",
    "R": "GGRGGRGGR",
    "F": "BBWRRWRRW",
    "L": "OOOBBBBBB",
    "B": "YGGYOOYOO",
    "D": "WWOWWOWWG",
}

color_to_face = {
    faces["U"][4]: "U",
    faces["R"][4]: "R",
    faces["F"][4]: "F",
    faces["D"][4]: "D",
    faces["L"][4]: "L",
    faces["B"][4]: "B",
}

cube_string = ""
for face in ["U", "R", "F", "D", "L", "B"]:
    for sticker in faces[face]:
        cube_string += color_to_face[sticker]

try:
    solution = kociemba.solve(cube_string)
    print("Solution:", solution)
except Exception as e:
    print("Solver error:", e)
