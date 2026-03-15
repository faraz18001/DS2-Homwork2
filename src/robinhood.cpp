#include "robinhood.hpp"

RobinHoodTable::RobinHoodTable(size_t size) : BaseHashTable(size) {}
bool RobinHoodTable::insert(int key) {
    if (this->size == this->capacity) {
        return false;
    }

    int h = hash_fn(key);

    int current_key = key;

    int my_prob_distance = 0;
    for (int i = 0; i < capacity; i++) {
        int index = (h + i) % capacity;
        if (table[index].occupied == false) {
            table[index].key           = current_key;
            table[index].occupied      = true;
            table[index].probeDistance = my_prob_distance;
            size++;
            return true;
        }

        else if (table[index].occupied == true) {
            if (my_prob_distance > table[index].probeDistance) {
                int exisiting_key  = table[index].key;
                int exisiting_Dist = table[index].probeDistance;

                table[index].key           = current_key;
                table[index].probeDistance = my_prob_distance;

                current_key      = exisiting_key;
                my_prob_distance = exisiting_Dist;
            }
        }
        my_prob_distance++;
    }
    return false;
}

bool RobinHoodTable::search(int key, int& probeCount) const {
    probeCount = 0;

    int h = hash_fn(key);

    for (int i = 0; i < capacity; i++) {
        int index = (h + i) % capacity;
        probeCount++;

        if (table[index].occupied == false) {
            return false;
        }
        if (table[index].probeDistance < i) {
            return false;
        }

        if (table[index].key == key) {
            return true;
        }
    }
    return false;
}

bool RobinHoodTable::remove(int key) {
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