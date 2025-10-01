#!/usr/bin/env python3

#     http://example.org/index.html

	

import socket
import sys
import ssl
import os, time
	



HEADER_TABLE = {
	"Connection": "keep-alive",
	"User-Agent": "Tyranosaurus of a sexual nature",

}



ENTITIES_TABLE = {
	"&lt" : "<",
	"&gt" : ">"
}





class URL:
	
	def __init__(self,url):


		try : self.scheme,url = url.split("://",1);	
		except ValueError:
			self.scheme,url = url.split(":",1);
			if self.scheme == "data":
				self.Content_type,self.content = url.split(",",1)
		if "view-source" in self.scheme :
			self.source_check ,self.scheme = self.scheme.split(":",1);
		else : self.source_check = None;
		assert self.scheme in [ "http" , "https","file","data"];
		if self.scheme in ["http","file","data"] :
			self.port = 80;
		if self.scheme == "https":
			self.port =443;
		if "/" not in url:
			url += "/";
		self.host,url = url.split("/",1);
		if ":" in self.host :
			self.host,port = self.host.split(":",1);
			self.port = int(port);
		self.path = "/" + url;

	def request(self):

		if self.scheme == "file":
			fd = os.system("open {}".format(str(self.path)));
			content = None;
			time.sleep(3)
			os.close(fd);
			TYPE_FLAG = "FILE_TYPE";
		if self.scheme == "data":
			
			content = self.content;
			TYPE_FLAG = "DATA_TYPE";
		if self.scheme in ["http" ,"https"]:
			
			TYPE_FLAG = "HTTP";
			s = socket.socket( 
				family = socket.AF_INET,
				type=socket.SOCK_STREAM,
				proto=socket.IPPROTO_TCP
				);
			s.connect((self.host,self.port));
			if self.scheme == "https":
				ctx = ssl.create_default_context();
				s = ctx.wrap_socket(s,server_hostname=self.host);
			request  = "GET {} HTTP/1.0\r\n".format(self.path);
			request += "HOST: {}\r\n".format(self.host);
			## EXTRA HEADERS ##

			for k,v in HEADER_TABLE.items():
				request+= k+":"+" "+v+"\r\n";
			
			request += "\r\n";
			print("REQUEST:\n\n",request);
			s.send(request.encode("utf8"));
			
			res = s.makefile('r',encoding='utf8',newline="\r\n");
			

			statusline = res.readline();
			print("RESPOND\n\n",statusline);
			HTTP_VERSION , STATUS , GESTUR = statusline.split(" " ,2);
			response_headers = {};
			while True:
				line = res.readline();

				if line == "\r\n": break;
				HEADER,VALUE = line.split(":",1);
				response_headers[HEADER.casefold()] = VALUE.strip();
			content_length = response_headers["content-length"];

			print(response_headers)
			if int(STATUS) in range(300,399):
				url = response_headers["location"];
				if self.scheme not in url:
					url = self.scheme+"://"+self.host+response_headers["location"]
				load(URL(url))
			assert "transfer-encoding" not in response_headers;
			assert "content-encoding"  not in response_headers;
			content = res.read(int(content_length));
			s.close();
			
		if self.source_check != None and self.source_check == "view-source":
			TYPE_FLAG = "VIEW_SOURCE"
	
		return content , TYPE_FLAG

	def requestData(self):
		#TODO: WTF MAKE THIS LIKE A HUMAN BEING WOULD RETARD
		if self.Content_type =="text/html":
			for i in range(2,len(sys.argv)):
				self.content += " {}".format(sys.argv[i]);
			self.content = EntitiesHandler(self.content);
			html_context = "\n\r<html>\n\t<body>\n\t\t"+self.content+"\n\t</body>\n</html>\n\r";
			return html_context
					


		
# DISPLAY HTML


def show(body,TEXT_TYPE):


	if TEXT_TYPE == "DATA_TYPE":
		for c in body :
			print(c,end="");
	elif TEXT_TYPE == "VIEW_SOURCE":
		for c in body :
			print(c,end="");
	#elif TEXT_TYPE == "view-source":
		#TODO : EXERCISE OF VIEW SOURCE;
	elif TEXT_TYPE == "HTTP":
		in_tag = False;
		
		for c in body:
			if c == "<":
				in_tag = True;
			elif c == ">":
				in_tag = False;
			elif not in_tag:
				print(c,end="");

def load(url):
	body , TYPE_FLAG = url.request();

	if TYPE_FLAG == "FILE_TYPE":
		return 0;
	if TYPE_FLAG  == "DATA_TYPE":
		body = url.requestData();
	show(body,TYPE_FLAG);



			

def Caching(url,body):



	return body , Cache_flag;



def EntitiesHandler(body):
	context = ""
	i = 0;		
	while i < len(body):
		Entity_len , Entity_type = 0 , "";
		if body[i] == "&":
			while body[i] != ";":
				Entity_len +=1;
				Entity_type += body[i];
				i+=1;
			Entity_len +=1;
			i +=1;
			context+= ENTITIES_TABLE[Entity_type];
		context += body[i];
		i +=1;
	return context;








if __name__ == "__main__":
	if len(sys.argv) == 1 :
		url = "file:///Users/anthonykassis/Documents/FUN/web_browser/INTRO.txt"
		load(URL(url));
	else:
		load(URL(sys.argv[1]));
	























