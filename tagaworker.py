#!/usr/bin/env python

from lxml import html
import requests
import re
from urlparse import urlparse
import urllib2
#import pysolr
import hashlib
import nltk
from bs4 import BeautifulSoup, Comment
import sys
import collections
#import base64
import base58
import html2text
import os
import platform

reload(sys)
sys.setdefaultencoding('utf8')

data_dir="data"
dictionary_dir="dictionary"
words_dir="words"

def creation_date(path_to_file):
	if platform.system() == 'Windows':
		return os.path.getctime(path_to_file)
	if platform.system() == 'Linux':
		return os.path.getctime(path_to_file)

def build_hash (input_string):
	"""This function creates
	a hash"""
	#h = hashlib.new('sha256')
	#h.update(input_string.encode('utf-8'))
	#hashid = h.hexdigest()
	#return hashid
	#return base64.b64encode(input_string)
	return base58.b58encode(input_string)

def decode_hash (input_string):
	return base58.b58decode(input_string)

def main():
	#import argparse
	url = sys.argv[1]

	'''Commented things
	stdout = buffer(sys.stdout)

    	parser = argparse.ArgumentParser(description=main.__doc__)
    	parser.add_argument(
        	'file',
	        metavar='FILE',
        	nargs='?',
	        type=argparse.FileType('r'),
	        default='-')
	parser.add_argument(
        	'-d', '--decode',
	        action='store_true',
        	help='decode data')
	parser.add_argument(
        	'-c', '--check',
	        action='store_true',
        	help='append a checksum before encoding')

	args = parser.parse_args()

	fun = {
        	(False, False): b58encode,
	        (False, True): b58encode_check,
        	(True, False): b58decode,
	        (True, True): b58decode_check
	    }[(args.decode, args.check)]

	    data = buffer(args.file).read().rstrip(b'\n')

	    try:
        	result = fun(data)
	    except Exception as e:
        	sys.exit(e)

	    if not isinstance(result, bytes):
        	result = result.encode('ascii')

	    stdout.write(result)
	'''

	#if not (url = sys.argv[1]):
	#	print("Attention: Argument must be a URL link. Exiting.")
	#	sys.exit()

	#url = 'http://monster.com'
	#h = hashlib.new('sha256')
	#h.update(url)
	#hashid = h.hexdigest()
	#  hashid=base64.b64encode(url)
	#  print("hashid=",hashid)
	#  print ("====================")

	page = requests.get(url)

	if page.status_code == 404:
		print('Attention: The page ' + url + ' does not exist: error 404. Exiting.')
		sys.exit()

	tree = html.fromstring(page.content)

	#for alt in tree.xpath('//a[@title]/@href'):
	#        print(alt)

	out = urlparse(url)

	#print (page.content)
	#print (out.scheme)
	#print (out.netloc)
	#print ("+++++++++++++++++++")

	my_list = []
	for alt in tree.xpath('//a[@title]/@href'):
	        replaced = re.sub('^#$', '', alt)
		replaced = re.sub('^\?[a-zA-Z]*$', '', replaced)
		#replaced = re.sub('^\n$', '', replaced)
		replaced = re.sub('^//', out.scheme + '://', replaced)
        	replaced = re.sub('^/', out.scheme + '://' + out.netloc, replaced)
		#replaced = re.sub('.*#[a-zA-Z]*$', out.scheme + '://' + out.netloc, replaced)
		if not re.match(r'^\s*$', replaced):
			my_list.append(replaced)
			#print(replaced)
	# unique URL values are sorted
	mylist = sorted(set(my_list))
	## Search and print each element of the words list from html
	for element in mylist:
		print(mylist[mylist.index(element)])

	#url = "http://news.bbc.co.uk/2/hi/health/2284783.stm"
	#html = urlopen(url).read()
	#raw = nltk.clean_html(html)

	#html = urllib2.urlopen(url).read()
	#soup = BeautifulSoup(html)
	soup = BeautifulSoup(page.content,"html.parser")
	title = soup.findAll("title")

	#print ("xxxxxxxxxxx1.0xxxxxxxx")
	print (title)
	#print ("xxxxxxxxxxx1.1xxxxxxxx")
	#
	# WORDS IN A LIST
	#
	# kill all script and style elements
	for script in soup(["script", "style"]):
	    script.extract()    # rip it out
	print ("~~~~~~~~~~~~~1.05~~~~~~~~~~~~")
	# get text
	h = html2text.HTML2Text()
	h.ignore_links = True
	print h.handle(page.content)

	print ("~~~~~~~~~~~~~1.10~~~~~~~~~~~~")

	#random_state = random.choice(states.split())

	print ("~~~~~~~~~~~~~~1.15~~~~~~~~~~~~")
	text = soup.get_text()
	# break into lines and remove leading and trailing space on each
	lines = (line.strip() for line in text.splitlines())
	# break multi-headlines into a line each
	chunks = (phrase.strip() for line in lines for phrase in line.split(' '))
	# drop blank lines
	text = '\n'.join(chunk for chunk in chunks if chunk).lower()
	# all words more than one per line (sometimes)
	#print(text)

	print ("+++++++1.2+++++++++++++")
	## eliminate new lines and tabs
	text = re.sub('\n', ' ', text)
	text = re.sub('\t', ' ', text)
	text = re.sub('\r', ' ', text)
	text = re.sub('\.', ' ', text)
	text = re.sub('\"', ' ', text)
	text = re.sub('\(', ' ', text)
	text = re.sub('\)', ' ', text)
	#ten_k = ten_k.strip().replace("\t", " ").replace("\r", " ").replace('\n', ' ')

	## split into words
	word_list = text.split(' ')
	word_list = list(set(word_list))
	#word_list = list(set(text))

	while '' in word_list:
		word_list.pop(word_list.index(''))
	#print (word_list)

	#c = collections.Counter(word_list)
	#c.keys()
	#print(c)
	print ("*******1.3*************")

	#comments = soup.findAll(text=lambda text:isinstance(text))
	#[comment.extract() for comment in comments]
	#print soup
	#print ("%%%%%%%%%%1.4%%%%%%%%%%%")
	#word_list=list(set(h.handle(page.content)))

	#URLs
	for element in mylist:
		url_hash=build_hash(mylist[mylist.index(element)])
		file_data=open(data_dir + "/" + url_hash, "w")
		file_data.close()
		for word in word_list:
			#print ("word: ",word)
			word_hash=build_hash(word.encode('utf-8'))
			hashed_long_name = word_hash + '-' + url_hash
			if len(hashed_long_name) < 255:
                                file_dictionary=open(dictionary_dir + "/" + hashed_long_name, "w")
                                file_dictionary.close()
                                file_words=open(words_dir + "/" + word_hash, "w")
                                file_words.close()

if __name__=="__main__":
    main()

