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

#let input = read("input")

#let buttons = input.split(" ").map(x => x.slice(1, -1))

#let res = ()
#res.push(0)
#let stacks = ()
#stacks.push(buttons.map(x => compute_op(0, x)))
#for e in stacks.at(0) {
  res.push(e)
}
#for i in range(9) {
  stacks.push(())
}

#while stacks.any(x => x.len() > 0) {
  for i in range(10) {
    while stacks.at(i).len() > 0 {
      let value = stacks.at(i).pop()
      for button in buttons {
        let output = compute_op(value, button)
        if output < 10000 and not res.contains(output){
          res.push(output)
          let index = calc.quo(output, 1000)
          stacks.at(index).push(output)
        }
      }
    }
  }
}

#res.sum()
