from codecs import getincrementaldecoder


def lines(chunks):
    output = []
    carry = ''
    decoder = getincrementaldecoder('utf-8')()
    for chunk in chunks:
        carry += decoder.decode(chunk)
        while '\n' in carry:
            line, carry = carry.split('\n', 1)
            output.append(line.removesuffix('\r'))
    carry += decoder.decode(b'', final=True)
    if carry:
        output.append(carry)
    return output
