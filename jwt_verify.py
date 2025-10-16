#!/usr/bin/env python3

import jwt # pip install pyjwt # https://pypi.org/project/PyJWT/
import argparse
import sys
import json


def decode_JWT(token, secretkey, audience=None):
    ''' Decodes and verifies signature of JWT using algorithm and key '''
    pass


def decode_JWT_from_file(filename, secretkey, audience):
    ''' Wraps the decode_JWT function if JWT is supplied in a file '''
    pass




def main():
    pass

if __name__ == "__main__":

    # Main check
    main()
