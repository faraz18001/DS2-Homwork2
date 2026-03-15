#include "linear.hpp"

#include <new>

LinearProbingTable::LinearProbingTable(size_t size) : BaseHashTable(size) {}

bool LinearProbingTable::insert(int key) {
    if (size == capacity) {
        return false;
    }

    int h = hash_fn(key);
    for (int i = 0; i < capacity; i++) {
        int next_prob_index = (h + i) % capacity;

        if (table[next_prob_index].occupied == false) {
            table[next_prob_index].key           = key;
            table[next_prob_index].occupied      = true;
            table[next_prob_index].probeDistance = i;
            size++;

            return true;
        }
    }
    return false;
}

bool LinearProbingTable::search(int key, int& probeCount) const {
    probeCount = 0;

    int h = hash_fn(key);

    for (int i = 0; i < capacity; i++) {
        int index = (h + i) % capacity;
        probeCount++;

        if (table[index].occupied == false) {
            return false;
        }

        if (table[index].key == key) {
            return true;
        }
    }
    return false;
}

bool LinearProbingTable::remove(int key) {
    int h = hash_fn(key);

    for (int i = 0; i < capacity; i++) {
        int index = (h + i) % capacity;

        if (table[index].occupied == false) {
            return false;
        }

        if (table[index].key == key) {
            table[index].occupied = false;
            size--;
            int index_right_now = index;

            int next_index = (index_right_now + 1) % capacity;

            while (table[next_index].occupied != false &&
                   table[next_index].probeDistance != 0) {
                table[index_right_now] = table[next_index];
                table[index_right_now].probeDistance--;

                table[next_index].occupied = false;

                index_right_now = next_index;

                next_index = (next_index + 1) % capacity;
            }

            return true;
        }
    }
    return false;
}
