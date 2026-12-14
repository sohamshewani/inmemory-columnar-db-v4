```c
#ifndef COLUMNAR_DB_H
#define COLUMNAR_DB_H

#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdbool.h>
#include <stdint.h>
#include "storage.h"
#include "compression.h"
#include "query.h"

// Define types and structures

// Columnar data structure
typedef struct ColumnarData {
    char *name;
    void *data;
    size_t size;
} ColumnarData;

// Storage module structure
typedef struct StorageModule StorageModule;
struct StorageModule {
    ColumnarData *columns;
    size_t column_count;
};

// Compression module structure
typedef struct CompressionModule CompressionModule;
struct CompressionModule {
    ColumnarData *columns;
    size_t column_count;
};

// Query execution module structure
typedef struct QueryExecutionModule QueryExecutionModule;
struct QueryExecutionModule {
    ColumnarData *query_result;
};

// Function prototypes
StorageModule *storage_init(void);
void storage_destroy(StorageModule *storage);
void storage_ingest_data(StorageModule *storage, const ColumnarData *columns);
ColumnarData *storage_get_column(StorageModule *storage, const char *column_name);

void compression_init(void);
void compression_destroy(CompressionModule *compression);
void compression_compress(CompressionModule *compression, ColumnarData *columns);

void query_init(void);
void query_destroy(QueryExecutionModule *query);
void query_execute(QueryExecutionModule *query, const ColumnarData *columns);

#endif
