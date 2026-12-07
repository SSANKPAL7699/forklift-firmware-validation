
CC = clang
CFLAGS = -Wall -Wextra -Werror -std=c11 -g -fPIC

UNAME_S := $(shell uname -s)

ifeq ($(UNAME_S),Darwin)
    TARGET = build/libcontroller.dylib
    SHARED_FLAGS = -dynamiclib
else
    TARGET = build/libcontroller.so
    SHARED_FLAGS = -shared
endif

SRC = firmware/controller.c
HEADER = firmware/controller.h

.PHONY: all clean test

all: $(TARGET)

$(TARGET): $(SRC) $(HEADER)
	mkdir -p build
	$(CC) $(CFLAGS) $(SHARED_FLAGS) $(SRC) -o $(TARGET) -lm

test: all
	python -m pytest -v

clean:
	rm -rf build
