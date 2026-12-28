from codecs import getincrementaldecoder


def lines(chunks):
    decoder = getincrementaldecoder('utf-8')(errors='strict')
    output = []
    carry = ''
    for chunk in chunks:
        carry += decoder.decode(chunk)
        while '\n' in carry:
            line, carry = carry.split('\n', 1)
            output.append(line.removesuffix('\r'))
    carry += decoder.decode(b'', final=True)
    if carry:
        output.append(carry)
    return output
