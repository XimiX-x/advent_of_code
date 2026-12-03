#let input = read("input")

#let field = ()
#for line in input.split("\n") {
  field.push(line)
}

#let nb_square = 0
#for i in range(field.len()) {
  for j in range(field.at(0).len()) {
    if field.at(i).at(j) == "#" {
      for k in range(1, calc.min(field.len()-i, field.at(0).len()-j)){
        if field.at(i).at(j+k) == "#" and field.at(i+k).at(j+k) == "#" and field.at(i+k).at(j) == "#" {
          nb_square += 1
        }
      }
    }
  }
}

#nb_square