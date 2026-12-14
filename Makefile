CC = gcc
CFLAGS = -Wall -g
LDFLAGS = -lm
INCS = -Iinclude
SRCS = src/columnar_db.c
OBJS = $(SRCS:.c=.o)
EXEC = columnar_db

all: $(EXEC)

$(EXEC): $(OBJS)
	$(CC) $(OBJS) $(LDFLAGS) -o $@

%.o: %.c
	$(CC) $(INCS) $(CFLAGS) -c $< -o $@

run: $(EXEC)
	./$(EXEC)

test: $(EXEC)
	python3 test/test_columnar_db.py

clean:
	rm -f $(OBJS) $(EXEC)
