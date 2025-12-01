#Unicode to UTF-8 Binary

hexa = input("Please enter a character in unicode: ");
bytelist = [];

#Unicode Hexadecimal to Binary Conversion
for di in hexa:
    binarydig = "";
    di = di.upper();
    match di:
        case "A":
            di = 10;
        case "B":
            di = 11;
        case "C":
            di = 12;
        case "D":
            di = 13;
        case "E":
            di = 14;
        case "F":
            di = 15;
        case _:
            di = int(di);
    while di != 0:
        binarydig = str(di % 2) + binarydig[0:];
        di //= 2;
    while len(binarydig) < 4:	#Pad binary 0s
        binarydig = "0" + binarydig;
    bytelist.append(binarydig);

bits = "".join(bytelist);		#Turn list into bits for use
for bit in bits:				#Disregard Leading 0 Bits
    if bit == "0":
        bits = bits[1:];
    else:
        break;
    
pad = len(bits);	#Length Variable of Bits
byts = 0;
if pad - 7 <= 0:	#Get amount of bytes to use
    byts = 1;
else:				
    byts = 2;
    test = 11;
    while pad > test:	#Test how many bytes to use
        test += 5;
        byts += 1;

if byts == 1:		#OutPut creation 1 byte
    zeros = 7 - pad;
    output = "0" + "0"*zeros + bits;
else:				#More than 1 byte
    zeros =  (11 + 5*(byts-2)) - pad;
    output = "1"*byts + "0" + "0"*zeros + bits;

#Add Dividers and Appeal - Final
if byts > 1:
    tempOut = [];
    count = 0;
    for bit in output:
        if count == 8:
            tempOut.append(output[:8]);
            output = "10" + output[8:];
        count += 1;
        if count == 6:
            count = 0;
            tempOut.append(output[:8]);
            output = "10" + output[8:];
    output = tempOut;

noSpace = "".join(output);	#Raw Binary
print("The UTF binary is:",noSpace);
appeal = output;
if byts > 1:
    appeal = " ".join(output);	#Spaced out Bytes for easier readability;
    print("Readable version :",appeal);




#Convert Back to Unicode

# appeal = input("Please enter the binary code for UTF, please seperate the bytes with a space: "); --------------- Switch to  User Input



UTF = appeal;
UTF = UTF.split(" ");	#Turn into list;
byts = len(UTF);		#Amount of Bytes used;

#Remove digits used to indicate row and byte
index = 0;
for byte in UTF:
    if index == 0:
        if byts == 1:
            UTF[0] = byte[1:];
        else:
            UTF[0] = byte[(1*byts+1):]
    else:
        UTF[index] = byte[2:];
    index += 1;
UTF = "".join(UTF);

#Fill 0s
if byts == 1:
    while len(UTF) < 8:
        UTF = "0" + UTF;

#Seperate into 4 bit;
indexMin = -3;
indexMax = 1;
count = 0;
hexa = [];
for bit in UTF:
    count += 1;
    if count == 4:
        hexa.append(UTF[indexMin:indexMax]);
        count = 0;
    indexMin += 1;
    indexMax += 1;

unicode = [];

for nibble in hexa: # Binary to Hexadecimal
    index = 3;
    tempbit = 0;
    for bit in nibble:
        tempbit += (2**index)*int(bit);
        index -= 1;
    tempbit = str(tempbit);
    match tempbit:
        case "10":
            tempbit = "A";
        case "11":
            tempbit = "B";
        case "12":
            tempbit = "C";
        case "13":
            tempbit = "D";
        case "14":
            tempbit = "E";
        case "15":
            tempbit = "F";
        case _:
            tempbit = tempbit;
    unicode.append(tempbit);
unicode = "".join(unicode);
print("Unicode Form :",unicode);
        
    
    
    
    

    
    