#let dec_to_oct(n) = {
  if n < 8 {
    return n
  }
  let rem = calc.rem(n, 8)
  return dec_to_oct(calc.quo(n - rem, 8)) * 10 + rem
}

#let compute_op(n, op) = {
  if op == "oct" {
    return dec_to_oct(n)
  } else if op == "bksp" {
    return calc.quo(n, 10)
  } else if op.at(0) == "*" {
    return n * int(op.slice(1))
  } else if op.at(0) == "/" {
    return calc.quo(n, int(op.slice(1)))
  }
  let catch = op.match(regex("(\d+)->(\d+)"))
  if catch != none {
    let capture = catch.captures
    return int(str(n).replace(capture.at(0), capture.at(1)))
  }
  return n * calc.pow(10, op.len()) + int(op)
}

#let apply_seq(inputs, end, buttons) = {
  let n = 0
  for j in range(end) {
    n = compute_op(n, buttons.at(inputs.at(j)))
  }
  return n
}

#let input = read("input")
#let nb_put = 3

#let buttons = input.split(" ").map(x => x.slice(1, -1))

#let res = ()
#res.push(0) // Useless but I want to keep it
#let inputs = range(nb_put).map(_ => 0)

#for i in range(nb_put) {
  let output = apply_seq(inputs, i+1, buttons)
  if not res.contains(output) {
    res.push(output)
  }
}

#while true {
  // [#inputs #res \ ]
  let k = nb_put -1
  while k > 0 and inputs.at(k) == buttons.len()-1 {
    inputs.at(k) = 0
    k -= 1
  }
  inputs.at(k) += 1
  if inputs.at(0) == buttons.len() {
    break
  }
  for j in range(k, nb_put) {
    let output = apply_seq(inputs, j+1, buttons)
    // [#inputs #output\ ]
    if not res.contains(output) {
      res.push(output)
    }
  }
}

#res.sum()
