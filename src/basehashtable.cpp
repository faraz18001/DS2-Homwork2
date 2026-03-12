#include "basehashtable.hpp"

#include <fstream>

BaseHashTable::BaseHashTable(uint64_t cap) : capacity(cap), size(0) {
    table.resize(capacity);
}

int BaseHashTable::hash_fn(int key) const {
    int index_to_put = key % capacity;

    if (index_to_put < 0) {
        index_to_put = index_to_put + capacity;
    }

    return index_to_put;
}

double BaseHashTable::getAvgProbeLength() const {
    if (size == 0) {
        return 0.0;
    }
    int total_prob_distance = 0;
    for (int i = 0; i < capacity; i++) {
        if (table[i].occupied) {
            total_prob_distance += table[i].probeDistance;
        }
    }
    return (double)total_prob_distance / size;
}

int BaseHashTable::getMaxProbeLength() const {
    if (size == 0) {
        return 0.0;
    }
    int max_prob_le = 0;
    for (int i = 0; i < capacity; i++) {
        if (table[i].occupied) {
            if (table[i].probeDistance > max_prob_le) {
                max_prob_le = table[i].probeDistance;
            }
        }
    }
    return max_prob_le;
}

std::map<int, int> BaseHashTable::getProbeDistribution() const {
    std::map<int, int> final_result;

    for (int i = 0; i < capacity; i++) {
        if (table[i].occupied) {
            final_result[table[i].probeDistance]++;
        }
    }

    return final_result;
}