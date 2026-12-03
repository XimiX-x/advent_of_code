#let input = read("input")

#let field = ()
#let trees = ()
#for line in input.split("\n") {
  field.push(line)
  trees.push(())
  for (j, elem) in line.clusters().enumerate() {
    if elem == "#" {
      trees.at(-1).push(j)
    }
  }
}

#let nb_square = 0
#for i in range(trees.len()) {
  for j in trees.at(i) {
    for ki in range(0, calc.min(field.len()-i, j+1)){
      for kkj in trees.at(i + ki) {
        let kj = kkj - j
        if calc.max(1, ki - j) <= kj and kj < calc.min(field.at(0).len()-j, field.len()-i -ki){
          if field.at(i+ki).at(j+kj) == "#" and field.at(i +kj).at(j -ki) == "#" and field.at(i+ki +kj).at(j -ki+kj) == "#" {
            nb_square += 1
          }
        }
      }
    }
  }
}

#nb_square
