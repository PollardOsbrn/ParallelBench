# ParallelBench Makefile (fallback kalo CMake ga ada)

CXX = g++
CXXFLAGS = -std=c++17 -O3 -march=native -fopenmp -I./include
LDFLAGS = -fopenmp

SRCDIR = src
BUILDDIR = build
BINDIR = bin

SOURCES = $(wildcard $(SRCDIR)/cpu/*.cpp) $(wildcard $(SRCDIR)/*.cpp)
OBJECTS = $(patsubst $(SRCDIR)/%.cpp,$(BUILDDIR)/%.o,$(SOURCES))

TARGET = $(BINDIR)/parallelbench

.PHONY: all clean test

all: $(TARGET)

$(TARGET): $(OBJECTS) | $(BINDIR)
	$(CXX) $(LDFLAGS) -o $@ $(OBJECTS)

$(BUILDDIR)/%.o: $(SRCDIR)/%.cpp | $(BUILDDIR)
	$(CXX) $(CXXFLAGS) -c -o $@ $<

$(BUILDDIR):
	mkdir -p $(BUILDDIR)/cpu

$(BINDIR):
	mkdir -p $(BINDIR)

clean:
	rm -rf $(BUILDDIR) $(BINDIR)

test: $(TARGET)
	$(TARGET) --algo sorting --sizes 1000 --iter 3

run: $(TARGET)
	$(TARGET) --algo all --sizes 1000,10000 --iter 5 --output ./results

# hmm ini makefile kurang proper sih, tp works
