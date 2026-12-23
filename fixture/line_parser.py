def lines(chunks):
    output = []
    carry = ''
    for chunk in chunks:
        carry += chunk.decode('utf-8')
        while '\n' in carry:
            line, carry = carry.split('\n', 1)
            output.append(line.rstrip('\r'))
    if carry:
        output.append(carry.rstrip('\r'))
    return output
